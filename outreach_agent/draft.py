from .validation import validate
from .email import email
from .social import social
from .local_llm import generate
from .store import new


def draft(payload):
    channel, purpose, business, details = validate(payload)
    result = generate(channel, purpose, business, details)
    if result:
        return new(channel, result, "local-llm")
    text = (
        email(purpose, business, details)
        if channel == "email"
        else social(channel, purpose, business, details)
    )
    return new(channel, text, "template-fallback")
