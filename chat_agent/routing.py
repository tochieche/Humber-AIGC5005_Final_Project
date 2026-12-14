BOOKING = {"restaurant_reservation", "schedule_meeting"}
MANAGE = {"cancel_reservation", "confirm_reservation", "meeting_schedule"}


def route(intent):
    if intent in BOOKING:
        return "booking"
    if intent in MANAGE:
        return "manage"
    if intent == "oos":
        return "handoff"
    return "reply"
