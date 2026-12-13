from unittest.mock import patch

from outreach_agent.draft import draft
from outreach_agent.local_llm import generate


def test_local_ollama_disabled_by_default():
    with patch.dict("os.environ", {}, clear=True):
        assert generate("email", "promotion", "Demo", "Offer") is None


def test_ai_response_is_marked_as_local_llm():
    payload = {"channel": "email", "purpose": "promotion", "business": "Demo", "details": "Offer"}
    with patch("outreach_agent.draft.generate", return_value="AI draft"):
        result = draft(payload)
    assert result["mode"] == "local-llm"
    assert result["text"] == "AI draft"


def test_unreachable_ollama_falls_back_to_none():
    with patch.dict("os.environ", {"OLLAMA_MODEL": "demo"}):
        with patch("outreach_agent.local_llm.urlopen", side_effect=OSError):
            assert generate("email", "promotion", "Demo", "Offer") is None
