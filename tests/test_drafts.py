from unittest.mock import patch

import pytest

from outreach_agent.draft import draft

GOOD = {
    "channel": "email",
    "purpose": "promotion",
    "business": "Maple and Oak",
    "details": "Dinner slots open",
}


def make(**change):
    with patch("outreach_agent.draft.generate", return_value=None):
        return draft({**GOOD, **change})


def test_email_fallback_includes_facts_and_opt_out():
    result = make()
    assert result["mode"] == "template-fallback"
    assert "Dinner slots open" in result["text"]
    assert "opt out" in result["text"]


@pytest.mark.parametrize(
    "channel, expected",
    [
        ("instagram", "#LocalDining"),
        ("facebook", "Contact our team"),
        ("linkedin", "connecting with our community"),
    ],
)
def test_social_caption_is_platform_specific(channel, expected):
    assert expected in make(channel=channel)["text"]


def test_new_draft_starts_as_draft_with_unique_id():
    first, second = make(), make()
    assert first["status"] == "draft"
    assert first["id"] != second["id"]
