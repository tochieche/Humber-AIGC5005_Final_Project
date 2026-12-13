from unittest.mock import patch

import pytest

from outreach_agent.approve import approve
from outreach_agent.draft import draft


def make(channel):
    payload = {"channel": channel, "purpose": "promotion", "business": "Demo", "details": "Offer"}
    with patch("outreach_agent.draft.generate", return_value=None):
        return draft(payload)


@pytest.mark.parametrize("consent", [None, False, "yes", 1])
def test_email_approval_requires_explicit_boolean_consent(consent):
    ref = make("email")["id"]
    with pytest.raises(ValueError):
        approve({"id": ref, "text": "Edited", "consent": consent})


def test_approved_draft_records_edit_without_sending():
    ref = make("email")["id"]
    result = approve({"id": ref, "text": " Edited text ", "consent": True})
    assert result["text"] == "Edited text"
    assert result["status"] == "approved (simulated; not sent)"


def test_prevent_double_approval():
    ref = make("facebook")["id"]
    approve({"id": ref, "text": "Approved caption"})
    with pytest.raises(ValueError):
        approve({"id": ref, "text": "Approved caption"})


def test_unknown_draft_is_rejected():
    with pytest.raises(ValueError):
        approve({"id": "missing", "text": "Hello"})
