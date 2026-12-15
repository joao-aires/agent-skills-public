# ECR: T10 roster list, search and filters

- **Status:** in progress (implementation done; testing next)
- **Risk tier:** R1
- **Ticket:** T10 in the [project plan](../../plan/project-plan.md)

## Change

The practitioner's Clientes roster: connected clients with their last log, days logged in the last 7 days,
unread messages and connection date; search by name; filters new, inactive and unread. Ended connections
stay out of the working roster.

## Requirements

FR-roster-001, FR-roster-002, FR-roster-003 and FR-roster-004 in the [SRS](../../requirements/srs.md), unchanged.
FR-roster-005 is only respected here (ended connections are excluded); its separate list is T15's.

## Design

UX S3 in the [UX/UI design specification](../../design/ux-spec.md). The roster is computed in
`backend/roster.py` from client records the client-data boundary supplies.

## Implementation

`backend/roster.py` and `backend/tests/test_roster.py`. The unit tests pass.

## Verification

Not started.
