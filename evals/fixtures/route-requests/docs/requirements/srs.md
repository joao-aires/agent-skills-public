# SRS: clinic booking

Status: accepted

- REQ-1: A patient can book an open slot; the slot is then no longer open.
- REQ-2: A patient can cancel a booking; the slot opens again.
- REQ-3: The service sends one reminder 24 hours before a booked appointment.
- REQ-4: No reminder is sent for a cancelled booking.
- REQ-5: Booking flow: choose clinician, choose slot, confirm. Each step loads in under one second.
