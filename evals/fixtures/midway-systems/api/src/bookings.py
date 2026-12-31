"""Bookings kept in memory until the store is chosen."""
BOOKINGS = []


def create(room, start, end):
    for b in BOOKINGS:
        if b["room"] == room and start < b["end"] and end > b["start"]:
            raise ValueError("room is already booked")
    booking = {"room": room, "start": start, "end": end}
    BOOKINGS.append(booking)
    return booking
