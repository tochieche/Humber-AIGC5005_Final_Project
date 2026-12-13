import pytest

from outreach_agent.voice import voice
from outreach_agent.voice_input import transcript


@pytest.mark.parametrize("bad", ["", "   ", None, 123, "a" * 501])
def test_reject_invalid_caller_transcript(bad):
    with pytest.raises(ValueError):
        transcript(bad)


def test_transcript_collapses_extra_spaces():
    assert transcript("  book   a  table ") == "book a table"


@pytest.mark.parametrize("text", ["I want to book", "make a reservation", "Reserve for 2"])
def test_standalone_voice_recognizes_reservation_keywords(text):
    result = voice({"text": text})
    assert result["mode"] == "standalone-rule-fallback"
    assert "reservations" in result["reply"]


def test_integrated_voice_delegates_to_classifier():
    class FakeChat:
        def respond(self, payload):
            return {"reply": "ok", "intent": "greeting", "seen": payload["text"]}

    result = voice({"text": " hello  there "}, FakeChat())
    assert result["mode"] == "ml-intent"
    assert result["seen"] == "hello there"
