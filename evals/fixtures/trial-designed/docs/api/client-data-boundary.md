# Client-data boundary contract (summary)

- **Status:** accepted 2026-12-15 (summary level; field schemas are fixed in T2)
- **Scope:** the interface between the practitioner platform and the client app, or its stub. The practitioner's own HTTP API (browser to backend) is a separate contract, generated from the backend once it exists.
- **Decision:** [ADR 0002](../decisions/0002-client-data-boundary.md)
- **Requirements:** [SRS](../requirements/srs.md) FR-cdata-001 to 006

This is a summary-level contract. Field-level schemas, versioning and transport (HTTP webhooks or a queue) are decided when the real integration is designed with the client-app owner (ASM-004). The stub implements the same operations in-process.

## Conventions
- Every inbound event has an `event_id` (unique), a `client_ref` (opaque, stable ID of the client in the client app), `occurred_at`, and a `schema_version`.
- Delivery is at least once and ordered per `client_ref`. The platform deduplicates by `event_id`. A repeated event has no further effect.
- The source reports `last_synced_at` for each client and a health state (`ok`, `degraded`, `unavailable`).
- Times are UTC. Day summaries carry the client's local date (ASM-003).
- Errors: a pull for a client whose connection is not active returns `not_connected` and no data. A source outage returns `unavailable`. Neither is ever mapped to "no data".

## Inbound events (source to platform)
| Event | Carries | Effect |
| --- | --- | --- |
| `invitation.confirmed` | `invitation_id`, `client_ref`, display name, `consent_version`, `confirmed_at` | Creates the connection (FR-conn-005) or refuses it if the client has an active practitioner (FR-conn-006) |
| `connection.ended` | `client_ref`, `ended_by` (`client`), `ended_at` | Ends the connection and purges (FR-conn-008, ADR 0002) |
| `client.message` | `message_id`, `client_ref`, text, `sent_at` | Adds to the thread, marks it unread (FR-msg-002) |
| `day.summary` | `client_ref`, local date, logged flag, intake totals, target for that day (may be absent), `updated_at` | Upserts the day in the projection |
| `weight.entry` | `client_ref`, local date, value, unit, `updated_at` | Upserts the weight point |

## Pull operations (platform to source)
| Operation | Returns |
| --- | --- |
| `get_day_detail(client_ref, local_date)` | Foods and portions logged that day (FR-record-004). Not stored |
| `backfill(client_ref, since)` | Day summaries and weights from the consent time onward, as events. Never data from before `since` (FR-conn-011) |
| `get_status(client_ref)` | `last_synced_at` and the health state |

## Outbound commands (platform to source)
All carry an idempotency key, and a retry does not duplicate (FR-msg-003).
| Command | Purpose |
| --- | --- |
| `publish_invitation(invitation_id, code, link, expires_at)` | Lets the client app resolve the link or code (FR-conn-001, 002) |
| `revoke_invitation(invitation_id)` | FR-conn-003 |
| `send_message(message_id, client_ref, text)` | Practitioner message to the client (FR-msg-001) |
| `end_connection(client_ref)` | The practitioner ended the connection (FR-conn-007) |

## Stub behavior (FR-cdata-002, 003, 006)
- Holds synthetic clients covering every scenario in FR-cdata-002.
- A control surface, available only outside production, can trigger any inbound event and set the health state.
- Every practitioner screen shows the test-data label while the stub is active.

## Contract tests (FR-cdata-005)
One shared suite runs against any adapter: event dedupe and ordering, the purge on `connection.ended`, `not_connected` for an ended connection, unavailable handling, backfill never returning data before `since`, and idempotent commands.
