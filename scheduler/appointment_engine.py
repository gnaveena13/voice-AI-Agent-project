
appointments = []

def create_booking(doctor, date):

    slot = "10:00 AM"

    for a in appointments:
        if a["doctor"] == doctor and a["date"] == date and a["slot"] == slot:
            return "Slot unavailable. Try 2:00 PM"

    booking = {
        "doctor": doctor,
        "date": date,
        "slot": slot
    }

    appointments.append(booking)
    return slot


def cancel_booking():
    if appointments:
        appointments.pop()


def reschedule_booking():
    if appointments:
        appointments[0]["slot"] = "2:00 PM"
        return "2:00 PM"
    return "No appointment found"
