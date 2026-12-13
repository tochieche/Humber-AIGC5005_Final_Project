def email(purpose, business, details):
    subject = {
        "booking_confirmation": "Reservation details",
        "promotion": "An update from our team",
        "follow_up": "Following up",
    }[purpose]
    return f"Subject: {subject} | {business}\n\nHello,\n\n{details}.\n\nPlease contact our team if you have questions.\n\nThank you,\n{business}\n\nReply STOP to opt out of promotional follow-ups."
