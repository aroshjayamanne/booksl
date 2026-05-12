from datetime import datetime, timedelta


def generate_slots(open_time, close_time, slot_duration_minutes=15):
    slots = []

    current = datetime.strptime(open_time, "%H:%M")
    end = datetime.strptime(close_time, "%H:%M")
    duration = timedelta(minutes=slot_duration_minutes)

    while current < end:
        slots.append(current.strftime("%H:%M"))
        current = current + duration

    return slots


if __name__ == "__main__":
    slots = generate_slots("09:00", "18:00")
    print(f"Total Slots: {len(slots)}")
    for slot in slots:
        print(slot)
