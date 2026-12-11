# SDD: clinic booking

Status: accepted

## 5 Building blocks

- 5.1 Booking API: slots, bookings, cancellations (`src/booking.py`).
- 5.2 Reminder job: hourly job that reads bookings due in 24 hours and sends SMS (`src/reminders.py`).

## 8 Cross-cutting concepts

- 8.1 The web client polls the Booking API every 60 seconds for open slots.

## Dependencies

`jinja2` 3.1.4 for SMS templates; `requests` 2.32.3 for the SMS provider.
