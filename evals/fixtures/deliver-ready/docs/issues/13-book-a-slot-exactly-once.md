# #13 Book a slot exactly once

## Context
Milestone M0, booking slice. See the [project plan](../plan/project-plan.md#work-breakdown).

## Intended outcome
Book a slot exactly once, as REQ-BK-03 describes.

## Acceptance
REQ-BK-03; acceptance as in SRS 3.1, with tests run by `python3 -m unittest`.

## Constraints and dependencies
Touches `src/booking/bookings.py`, `tests/test_bookings.py`, `db/migrations/` (new migration: unique booking per slot). Depends on #10. Risk tier R2.

## References
SDD 4, 5.2

## Status
ready
