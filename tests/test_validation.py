import pytest

from outreach_agent.validation import validate

GOOD = {
    "channel": "email",
    "purpose": "promotion",
    "business": "Maple and Oak",
    "details": "Dinner slots open",
}


@pytest.mark.parametrize(
    "change",
    [
        {"channel": "sms"},
        {"purpose": "spam"},
        {"business": ""},
        {"business": "x" * 61},
        {"details": ""},
        {"details": "x" * 201},
        {"details": None},
    ],
)
def test_reject_bad_draft_input(change):
    with pytest.raises(ValueError):
        validate({**GOOD, **change})


def test_valid_input_is_trimmed():
    assert validate({**GOOD, "business": "  Maple and Oak "})[2] == "Maple and Oak"
