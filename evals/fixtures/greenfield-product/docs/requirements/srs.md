# Software requirements specification: clinic booking

Status: chapter 3.1 accepted (2026-11-30); chapter 3.2 proposed

## 1. Introduction
Scope and audience as in the PRD (`docs/product/prd.md`).

## 3. Requirements

### 3.1 Booking (needed by M0)

| ID | Requirement | Acceptance |
| --- | --- | --- |
| REQ-BK-01 | A patient sees the open slots of one clinic for the next 14 days. | Only published, unbooked, unblocked slots are listed, in the clinic's time zone. |
| REQ-BK-02 | A patient holds a slot for 5 minutes while completing a booking. | A second hold on the same slot is refused while the first is active; the hold expires after 5 minutes. |
| REQ-BK-03 | Exactly one booking succeeds for a slot. | Two concurrent booking attempts on one slot produce one booking and one refusal that tells the patient the slot is gone. |
| REQ-BK-04 | A patient cancels their own booking up to 24 hours before it starts. | A cancellation inside 24 hours is refused with a message to call the clinic. |
| REQ-BK-05 | Front desk staff book and cancel on behalf of a patient. | Only front desk and clinic admin roles can act for another patient. |
| REQ-BK-06 | A patient lists their own upcoming bookings. | A patient never sees another patient's bookings. |

### 3.2 Reminders (needed by M1)

| ID | Requirement | Acceptance |
| --- | --- | --- |
| REQ-RM-01 | An SMS reminder goes out 24 hours before each booking. | Sent once; not sent for cancelled bookings. |

## 4. Quality requirements

| ID | Requirement |
| --- | --- |
| QR-01 | Listing slots and confirming a booking respond within 1 s at the 95th percentile on a mobile connection. |
