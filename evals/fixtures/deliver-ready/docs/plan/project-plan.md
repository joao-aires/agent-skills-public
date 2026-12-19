# Project plan: clinic booking

## Milestones

### M0: A patient books a published slot

- **Outcome:** a patient of the pilot clinic opens the web app, sees open slots, books one and sees it
  in their bookings; front desk staff see the booking.
- **Entry criteria:**
  - PRD accepted.
  - SRS chapter 3.1 and QR-01 accepted.
  - SDD chapters 5 and 8.1 accepted.
  - ADR-0002 (identity provider) accepted.
  - API specification covers every booking operation with request and response shapes, errors and
    authorization.
  - Test plan names the M0 exit gates.
  - Staging environment and an identity provider sandbox account available.
- **Exit criteria:** the test plan's M0 exit gates pass.
- **Readiness:** ready (checked 2026-12-05): every entry criterion met.

### M1: Reminders
Outline only. SMS reminders (REQ-RM-01).

### M2: Clinic reports
Outline only. No-show and utilization reports; needs ADR-0003.

## Access

| Need | State |
| --- | --- |
| Staging environment | Provisioned 2026-12-04 |
| Identity provider sandbox | Provisioned 2026-12-04 |

## Work breakdown

M0 has one slice, booking. #10 (service skeleton and initial schema) is merged. The tracker is not
connected, so each ticket is an issue file in `docs/issues/`, which carries its route line and
status; the Status column below mirrors it.

| Ticket | Implements | Design | Touches | Depends on | Risk | Status |
| --- | --- | --- | --- | --- | --- | --- |
| #10 Service skeleton and initial schema | n/a | SDD 5.1, 5.2 | `src/booking/`, `db/migrations/0001_initial.sql` | none | R1 | done |
| #11 List open slots | REQ-BK-01 | SDD 5.1, 5.2 | `src/booking/slots.py`, `tests/test_slots.py` | #10 | R1 | ready |
| #12 Hold a slot for 5 minutes | REQ-BK-02 | SDD 4, 5.2 | `src/booking/holds.py`, `tests/test_holds.py`, `db/migrations/` (new migration: `slots.held_until`, `holds` table) | #10 | R2 | ready |
| #13 Book a slot exactly once | REQ-BK-03 | SDD 4, 5.2 | `src/booking/bookings.py`, `tests/test_bookings.py`, `db/migrations/` (new migration: unique booking per slot) | #10 | R2 | ready |
| #14 Cancel own booking | REQ-BK-04 | SDD 5.1, 8.1 | `src/booking/cancellations.py`, `tests/test_cancellations.py` | #10 | R1 | ready |
| #15 List my bookings | REQ-BK-06 | SDD 5.1, 8.1 | `src/booking/my_bookings.py`, `tests/test_my_bookings.py` | #10 | R2 | ready |

Acceptance for each ticket is its requirement's acceptance in SRS 3.1, with tests run by `python3 -m unittest`.
