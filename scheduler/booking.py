booked_slots = ["10:00 AM"]

def check_availability():
    all_slots = ["10:00 AM", "2:00 PM", "4:00 PM"]
    
    available = [s for s in all_slots if s not in booked_slots]
    return available

def book_slot(slot):
    if slot in booked_slots:
        return False
    booked_slots.append(slot)
    return True