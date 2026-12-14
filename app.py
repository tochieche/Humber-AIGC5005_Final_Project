"""Gradio grading app, with shared project APIs. Dashboard alternative: dashboard.py."""

import os
import gradio as gr
from chat_agent.api import respond
from booking_agent.api import create, list_bookings, cancel
from outreach_agent.api import voice, draft, approve
from chat_agent import api as chat


def ask(text):
    try:
        x = respond({"text": text})
        return f"{x['reply']}\n\nIntent: {x['intent']} | Confidence: {x['confidence']:.3f} | Action: {x['action']}"
    except (ValueError, TypeError, FileNotFoundError) as e:
        return f"Input/model error: {e}"


def reserve(name, email, date, time, party):
    try:
        return create({"name": name, "email": email, "date": date, "time": time, "party": party})
    except (ValueError, TypeError) as e:
        return {"error": str(e)}


def remove(ref):
    try:
        return cancel({"id": ref})
    except (ValueError, TypeError) as e:
        return {"error": str(e)}


def voice_reply(text):
    try:
        return voice({"text": text}, chat)["reply"]
    except (ValueError, TypeError, FileNotFoundError) as e:
        return f"Input/model error: {e}"


def make_draft(channel, purpose, business, details):
    try:
        x = draft(
            {"channel": channel, "purpose": purpose, "business": business, "details": details}
        )
        return x["id"], x["text"], x["mode"]
    except (ValueError, TypeError) as e:
        return "", "", str(e)


def confirm_draft(ref, text, consent):
    try:
        return approve({"id": ref, "text": text, "consent": consent})["status"]
    except (ValueError, TypeError) as e:
        return str(e)


with gr.Blocks(
    title="Capstone Feasibility Prototype for CodeFounder AI",
    theme=gr.themes.Soft(primary_hue="emerald"),
) as demo:
    gr.Markdown(
        "# Capstone Feasibility Prototype for CodeFounder AI\nRestaurant intent routing and local customer workflows. Demo data only; nothing sent externally."
    )
    with gr.Tab("Website assistant"):
        text = gr.Textbox(
            label="Customer message", placeholder="I'd like to reserve a table for two"
        )
        button = gr.Button("Send", variant="primary")
        answer = gr.Textbox(label="Agent response", lines=6)
        button.click(ask, text, answer, api_name="predict")
        text.submit(ask, text, answer)
    with gr.Tab("Reservations"):
        with gr.Row():
            name = gr.Textbox(label="Name")
            email = gr.Textbox(label="Email")
        with gr.Row():
            day = gr.Textbox(label="Date (YYYY-MM-DD)")
            clock = gr.Textbox(label="Time (HH:MM)", value="18:00")
            party = gr.Number(label="Party size", value=2, precision=0)
        booking = gr.JSON(label="Booking result")
        gr.Button("Confirm reservation", variant="primary").click(
            reserve, [name, email, day, clock, party], booking, api_name="reserve"
        )
        records = gr.JSON(label="Reservation list")
        gr.Button("Refresh list").click(list_bookings, None, records, api_name="list")
        ref = gr.Textbox(label="Cancellation reference")
        gr.Button("Cancel reservation").click(remove, ref, booking, api_name="cancel")
    with gr.Tab("Voice transcript"):
        gr.Markdown(
            "Type the caller's transcript. For microphone and browser speech playback, use the website dashboard."
        )
        transcript = gr.Textbox(label="Caller transcript")
        voice_result = gr.Textbox(label="Voice agent reply", lines=5)
        gr.Button("Respond").click(voice_reply, transcript, voice_result, api_name="voice")
    with gr.Tab("Campaign drafts"):
        channel = gr.Dropdown(
            ["email", "instagram", "facebook", "linkedin"], value="email", label="Channel"
        )
        purpose = gr.Dropdown(
            ["promotion", "booking_confirmation", "follow_up"], value="promotion", label="Purpose"
        )
        business = gr.Textbox(label="Business", value="Maple & Oak")
        details = gr.Textbox(label="Approved facts", value="Weekend dinner slots open")
        draft_id = gr.Textbox(label="Draft reference", interactive=False)
        draft_text = gr.Textbox(label="Editable draft", lines=7)
        mode = gr.Textbox(label="Mode", interactive=False)
        gr.Button("Generate draft", variant="primary").click(
            make_draft,
            [channel, purpose, business, details],
            [draft_id, draft_text, mode],
            api_name="draft",
        )
        consent = gr.Checkbox(label="Recipient consent confirmed for email")
        approval = gr.Textbox(label="Approval status")
        gr.Button("Approve simulated delivery").click(
            confirm_draft, [draft_id, draft_text, consent], approval, api_name="approve"
        )

if __name__ == "__main__":
    demo.launch(
        server_name=os.environ.get("GRADIO_SERVER_NAME", "127.0.0.1"),
        server_port=int(os.environ.get("GRADIO_SERVER_PORT", "7860")),
        show_error=False,
    )
