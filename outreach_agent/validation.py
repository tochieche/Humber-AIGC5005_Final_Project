CHANNELS = {"email", "instagram", "facebook", "linkedin"}
PURPOSES = {"booking_confirmation", "promotion", "follow_up"}


def validate(payload):
    channel = payload.get("channel")
    purpose = payload.get("purpose")
    business = payload.get("business")
    details = payload.get("details")
    if channel not in CHANNELS or purpose not in PURPOSES:
        raise ValueError("Unsupported channel or purpose")
    if not isinstance(business, str) or not 1 <= len(business.strip()) <= 60:
        raise ValueError("Business name must contain 1–60 characters")
    if not isinstance(details, str) or not 1 <= len(details.strip()) <= 200:
        raise ValueError("Details must contain 1–200 characters")
    return channel, purpose, business.strip(), details.strip()
