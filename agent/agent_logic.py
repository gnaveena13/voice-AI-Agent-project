
from agent.tools import book_appointment, cancel_appointment, reschedule_appointment

def process_request(text, language):

    text = text.lower()

    if "book" in text:
        return book_appointment("cardiologist", "tomorrow")

    if "cancel" in text:
        return cancel_appointment()

    if "reschedule" in text:
        return reschedule_appointment()

    return "Sorry, I did not understand your request."
