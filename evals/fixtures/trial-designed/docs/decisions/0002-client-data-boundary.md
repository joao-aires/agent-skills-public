# Receive client data through one boundary, as events and a per-connection projection that is purged on disconnect

- **Status:** accepted by the product owner on 2026-12-15
- **Date:** 2026-12-15
- **Owner:** product owner
- **Supersedes / superseded by:** none

## Context
Client data lives in the client app, which exists elsewhere. The platform needs it for the roster, the timeline and the trends. Until the real integration exists, a stub supplies it (FR-cdata-001 to 006). The requirements place several demands on the design:
- A practitioner's access stops immediately when a connection ends, and client-generated data is not accessible afterwards (FR-conn-007 to 009, ASM-001).
- After a reconnect, only data from the new consent onward is shown (FR-conn-011).
- When the source is down, the record shows the last known data with its time (FR-record-009, NFR-rel-001).
- Replacing the stub changes nothing the practitioner sees (FR-cdata-005).
- Health data should be copied no more than necessary (GDPR data minimization; legal analysis pending).

## Options considered
| Option | How | Main limit |
| --- | --- | --- |
| **1. Pull on demand** | The platform asks the source for everything on every screen; it stores no client data | Cannot show last known data when the source is down; slower roster; every screen depends on the source being up |
| **2. Events plus a per-connection projection** | The source pushes events (day summaries, weights, targets, messages, connection events). The platform keeps a small read-model per connection and purges it on disconnect. Food-level detail is pulled on demand and not stored | A copy of client summaries exists in the platform; a purge job and event ordering must be right |
| **3. Shared read access to the client app's database** | The platform reads the client app's tables directly | Couples the two products' schemas; bypasses the consent boundary; cannot be stubbed; rules out evolving the client app independently |

## Decision
Use **option 2**. The backend defines a `ClientDataSource` boundary with two directions, specified in the [boundary contract](../api/client-data-boundary.md):
- **Inbound:** events with a stable ID, delivered at least once and ordered per client. The platform deduplicates by event ID.
- **Pull:** food-level detail for one day, fetched when the practitioner opens it, and a backfill from the consent time when a connection starts.
- **Outbound:** invitation published or revoked, practitioner message sent, connection ended.

The stub and the real integration are two adapters of the same interface. Configuration selects one. Production refuses to start with the stub, and a separately labelled demo environment runs it.

On disconnect, the platform, in one transaction, marks the connection ended, deletes the projection, the client's messages and queued event payloads for that connection, and records a connection event. Practitioner-authored content stays: the context block, the practitioner's own sent messages, and later notes and plan history (ASM-001, DEC-011). The ended list shows connection dates and the context block only.

Chosen because it meets the last-known-data and immediate-revocation requirements together, keeps the stub and the real integration interchangeable, and limits what is copied to summaries.

## Consequences
- The platform holds a copy of client summaries and messages while connected. This is a privacy cost the security design must cover (retention, deletion, a purge test).
- The platform keeps the practitioner's own sent messages after disconnect and deletes the client's messages (DEC-011, decided 2026-12-15). The kept messages are not shown anywhere in M1, because the ended list shows dates and the context block only. Stored data that nobody can see, and that the practitioner cannot delete, needs a purpose or a deletion path. This is DEC-012 in the SRS.
- Ordering, deduplication and a replay path are required (a dead-letter list for events that cannot be applied).
- The real client app must later send these events and answer the pull operations (ASM-004). The contract is the first thing to review with whoever builds that side.
- Revisit if the client app cannot emit events, or if legal analysis requires storing no client data at all (then option 1, and the last-known-data requirement changes).

## Links
SRS: FR-cdata-001 to 006, FR-conn-005 to 011, FR-record-009, NFR-rel-001, ASM-001, ASM-004. [SDD](../architecture/sdd.md), [security design](../security/security-and-privacy.md).
