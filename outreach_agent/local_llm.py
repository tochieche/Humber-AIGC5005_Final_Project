import json
import os
from urllib.request import urlopen, Request


def generate(channel, purpose, business, details):
    model = os.environ.get("OLLAMA_MODEL")
    if not model:
        return None
    prompt = (
        "Draft a short editable "
        + channel
        + " message for "
        + purpose
        + ". Use only these supplied facts. "
        "Do not add discounts, claims or commitments. Include opt-out for promotional email. "
        "Business: " + business + "; facts: " + details
    )
    request = Request(
        "http://127.0.0.1:11434/api/generate",
        data=json.dumps(
            {"model": model, "prompt": prompt, "stream": False, "options": {"temperature": 0.2}}
        ).encode(),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=15) as response:
            result = json.load(response).get("response", "")
        return result.strip()[:1000] or None
    except (OSError, ValueError):
        return None
