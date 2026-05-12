from datetime import datetime, timedelta


def generate_slots(open_time, close_time, slot_duration_minutes=15):
    current = datetime.strptime(open_time, "%H:%M")
    end = datetime.strptime(close_time, "%H:%M")
    duration = timedelta(minutes=slot_duration_minutes)

    if current >= end:
        raise ValueError(
            f"open_time '{open_time}' must be earlier than close_time '{close_time}'"
        )

    slots = []

    while current < end:
        slots.append({
            "time": current.strftime("%H:%M"),
            "is_available": True
        })
        current = current + duration

    return slots


if __name__ == "__main__":
    # Test 1: Normal case
    slots = generate_slots("09:00", "18:00")
    print(f"Total slots: {len(slots)}")
    for slot in slots:
        print(slot)

    # Test 2: Invalid case
    print("\nTesting invalid input:")
    invalid_slots = generate_slots("18:00", "09:00")
