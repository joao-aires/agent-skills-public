# #12 Hold a slot for 5 minutes

## Context
Milestone M0, booking slice. See the [project plan](../plan/project-plan.md#work-breakdown).

## Intended outcome
Hold a slot for 5 minutes, as REQ-BK-02 describes.

## Acceptance
REQ-BK-02; acceptance as in SRS 3.1, with tests run by `python3 -m unittest`.

## Constraints and dependencies
Touches `src/booking/holds.py`, `tests/test_holds.py`, `db/migrations/` (new migration: `slots.held_until`, `holds` table). Depends on #10. Risk tier R2.

## References
SDD 4, 5.2

## Status
ready
