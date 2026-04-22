from scheduler.booking import check_availability, book_slot

def handle_intent(data):
    if data["intent"] == "book":
        slots = check_availability()

        if slots:
            return f"Available slots: {slots}"
        else:
            return "No slots available"

    elif data["intent"] == "cancel":
        return "Appointment cancelled"

    return "Sorry, I didn't understand"