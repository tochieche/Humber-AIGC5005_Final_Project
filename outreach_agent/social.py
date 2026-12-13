def social(channel, purpose, business, details):
    ending = {
        "instagram": "#LocalDining #VisitUs",
        "facebook": "Contact our team for details.",
        "linkedin": "We look forward to connecting with our community.",
    }[channel]
    return f"{business} | {purpose.replace('_', ' ').title()}\n\n{details}.\n\n{ending}"
