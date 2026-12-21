# Practitioner platform software requirements specification (M1 roster excerpt)

- **Status:** accepted for the M1 area on 2026-12-15 by the product owner.
- **Excerpt:** the roster requirements T10 implements. The full SRS covers the other M1 areas.

## Roster: Clientes (roster)

| ID | Requirement | Source | Pri | Status |
| --- | --- | --- | --- | --- |
| FR-roster-001 | The roster lists the practitioner's connected clients with: name, date of last log, days logged in the last 7 days, unread message indicator, and connection date. | dir §6, §7.2 | M | Accepted |
| FR-roster-002 | The practitioner can search the roster by client name. | dir §6 | M | Accepted |
| FR-roster-003 | The practitioner can filter the roster to: new, inactive, and has unread messages. "New" means connected within the last 7 days. "Inactive" means no log in the last 7 days (for a client connected more than 7 days). "Needs attention" is added in M3 when attention rules exist. | dir §6, §7.2, DEC-004 | M | Accepted |
| FR-roster-004 | A roster with no connected clients shows how to invite one. A search or filter with no matches says so and offers to clear it. | dir §7.2 | M | Accepted |
| FR-roster-005 | Ended connections do not appear in the working roster. They are reachable from a separate, clearly labelled list that shows the connection dates and the practitioner's context block, and no client data (FR-conn-009). The client's name is not shown. | dir §7.1, decided 2026-12-15 | M | Accepted |

