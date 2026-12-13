from .voice_input import transcript


def voice(payload, chat_module=None):
    text = transcript(payload.get("text"))
    if chat_module:
        response = chat_module.respond({"text": text})
        return {**response, "mode": "ml-intent"}
    lower = text.casefold()
    if any(word in lower for word in ("reserve", "book", "reservation")):
        reply = "I can help with reservations. In the integrated edition, open the booking form."
    else:
        reply = "I can help pass your question to restaurant staff."
    return {"reply": reply, "mode": "standalone-rule-fallback"}
