from .business import BUSINESS


def reply(intent):
    responses = {
        "restaurant_reservation": "I can help reserve a table. Please confirm the date, time, party size and contact details using the reservation form.",
        "schedule_meeting": "I can help arrange a visit. Please use the reservation form to confirm a time.",
        "cancel_reservation": "Use the reservation list to find your booking and explicitly confirm cancellation.",
        "confirm_reservation": "Check the reservation list for your confirmation reference.",
        "meeting_schedule": "Check the reservation list for your upcoming times.",
        "accept_reservations": f"Yes. We accept reservations for up to {BUSINESS['max_party']} guests.",
        "how_busy": "Check available times with staff or the reservation form; live occupancy is not available.",
        "restaurant_suggestion": BUSINESS["menu"],
        "restaurant_reviews": "I cannot verify customer reviews. Please check with staff.",
        "greeting": f"Welcome to {BUSINESS['name']}! How can I help?",
        "goodbye": "Thanks for visiting. Goodbye!",
        "thank_you": "You are welcome!",
        "oos": "I am not sure I can help with that. Please contact a staff member.",
    }
    return responses.get(intent, responses["oos"])
