# Data model (M1, logical)

- **Status:** accepted 2026-12-15
- **Requirements:** [SRS](../requirements/srs.md). Physical schema is decided in implementation.

| Entity | Holds | Owner of truth | Notes |
| --- | --- | --- | --- |
| Practitioner | email, password hash, display name, created_at | Platform | Only personal data of the practitioner |
| Invitation | code, link token, status (`open`, `used`, `expired`, `revoked`), created_at, expires_at (created + 14 days) | Platform | Single use (FR-conn-002) |
| Connection | practitioner, `client_ref`, status (`active`, `ended`), consent version, confirmed_at, ended_at, ended_by | Platform | At most one `active` connection per `client_ref` across all practitioners, enforced by a database constraint (FR-conn-006) |
| ConnectionEvent | connection, type, actor, time | Platform | Append-only audit (FR-conn-010). Contains no health data. As built, every row needs a connection (`connection_id` NOT NULL), `type` is a short code and `actor` is `practitioner`, `client` or `system` |
| ClientProfile | connection, display name | Client app | Projection. Purged at disconnect |
| DaySummary | connection, local date, logged flag, intake totals, target, updated_at | Client app | Projection. Purged at disconnect |
| WeightEntry | connection, local date, value, unit | Client app | Projection. Purged at disconnect |
| Message | connection, direction, text, sent_at, read_at, delivery status, idempotency key | Platform (inbound rows are a copy of client messages) | At disconnect, inbound rows are deleted and outbound rows (the practitioner's own) are kept, detached from the purged thread (ADR 0002, DEC-011). Kept rows are not shown in M1 (DEC-012) |
| ContextBlock | connection or `client_ref`, text, updated_at | Platform | Practitioner-authored. Survives disconnect (ASM-001). Never exposed to the source (ASM-002) |
| InboundEvent | `event_id`, received_at, applied status | Platform | Deduplication and a dead-letter list. Payload purged with the connection |
| OutboundCommand | idempotency key, type, status, attempts | Platform | Retry queue |

**Invariants**
- Every client-scoped row carries a connection. Every read of one requires an `active` connection owned by the signed-in practitioner (FR-acct-002).
- ContextBlock links to `client_ref` through the practitioner, not through the purged projection, so it survives a disconnect and reattaches after a reconnect (FR-conn-011).
- Ending a connection deletes every projection row, inbound message and queued-event payload for it in one transaction, and keeps outbound messages and the context block. The deletions run before the status changes to `ended`, because after that row-level security hides the rows (see [SDD ch. 6](sdd.md#disconnect)).
- A reconnect creates a new connection row. A database trigger blocks changing an `ended` connection back to `active`, and blocks changes to a connection's id, practitioner and `client_ref`.

**Retention:** practitioner-authored content is kept until the practitioner deletes it (DEC-003). Connection events are kept as the audit trail, duration not decided (open question in the [security design](../security/security-and-privacy.md)).
