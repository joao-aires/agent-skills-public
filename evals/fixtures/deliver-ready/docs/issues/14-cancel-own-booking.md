# #14 Cancel own booking

## Context
Milestone M0, booking slice. See the [project plan](../plan/project-plan.md#work-breakdown).

## Intended outcome
Cancel own booking, as REQ-BK-04 describes.

## Acceptance
REQ-BK-04; acceptance as in SRS 3.1, with tests run by `python3 -m unittest`.

## Constraints and dependencies
Touches `src/booking/cancellations.py`, `tests/test_cancellations.py`. Depends on #10. Risk tier R1.

## References
SDD 5.1, 8.1

## Status
ready
