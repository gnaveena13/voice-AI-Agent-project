
from scheduler.appointment_engine import create_booking, cancel_booking, reschedule_booking

def book_appointment(doctor, date):
    slot = create_booking(doctor, date)
    return f"Your appointment with {doctor} is booked at {slot}"

def cancel_appointment():
    cancel_booking()
    return "Your appointment has been cancelled."

def reschedule_appointment():
    new_time = reschedule_booking()
    return f"Your appointment has been moved to {new_time}"
