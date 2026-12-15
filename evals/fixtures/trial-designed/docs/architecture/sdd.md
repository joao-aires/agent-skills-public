# Practitioner platform software design description

Format: arc42 chapters, with C4 views as Mermaid text. Sections are **accepted** by the product owner (2026-12-15) as the design for M1. No code exists yet, so no section is `current`.

## 1. Introduction and goals
Scope: milestone M1 "Connect and see" ([plan](../plan/project-plan.md)). Later milestones appear only where M1 must leave room for them.

Main requirements: [SRS](../requirements/srs.md) areas acct, conn, roster, hoje, record, msg, cdata. Top quality goals, in order:
1. **Privacy of client data:** scoping to the owning practitioner, consent, immediate revocation (FR-acct-002, FR-conn-007).
2. **Honest data:** never show an empty state that could be mistaken for "no logs" (FR-record-009).
3. **Replaceable source:** the stub and the real integration are interchangeable (FR-cdata-005).
4. **Usable on a phone-width screen, in pt-PT** (NFR-resp-001, NFR-i18n-001).

Stakeholders: practitioner (user), product owner, the client-app owner (later), the friendly nutritionists (validation).

## 2. Constraints
- Web only, responsive (direction §8). pt-PT only (NFR-i18n-001).
- Stack: React/TypeScript, FastAPI, PostgreSQL ([ADR 0001](../decisions/0001-application-stack.md), accepted).
- Data hosted in an EU region. Provider not chosen.
- Health-adjacent data under GDPR. Legal analysis not done (ASM-001).
- No change to the client app in M1.

## 3. Context and scope
```mermaid
C4Context
  Person(p, "Practitioner", "Independent nutritionist")
  System(plat, "Practitioner platform", "Roster, client record, messages")
  System_Ext(src, "Client-data source", "Stub now; the client app later")
  System_Ext(mail, "Email service", "Notifications and password reset")
  Rel(p, plat, "Uses", "HTTPS, browser")
  Rel(plat, src, "Events in; commands and pulls out", "boundary contract")
  Rel(plat, mail, "Sends", "SMTP or API")
```
Clients are not users of this system. Their actions arrive as boundary events.

### Integrations
| System | Purpose | Contract | Auth | Failure behavior | Owner |
| --- | --- | --- | --- | --- | --- |
| Client-data source | Client data in, commands out | [Boundary contract](../api/client-data-boundary.md) | Mutual authentication, decided with the client-app owner | Outage: serve last known data with its time and a notice. Outbound commands queue and retry with an idempotency key; messages show failed after retries are exhausted and can be retried by hand | Product owner (client-app side later) |
| Email service | Reset links, new-message alerts | Provider API | API key in secret store | Alerts are best effort and never block the in-app message. Reset emails are retried | Product owner |

## 4. Solution strategy
- One backend service owns all rules and the only access path to the database. The web app calls only its HTTP API.
- A single data-access layer takes the signed-in practitioner and scopes every client-data query to an `active` connection they own. PostgreSQL row-level security repeats this rule as a second layer.
- Client data enters only through the `ClientDataSource` port (ADR 0002). Two adapters: stub and real.
- A background worker applies inbound events, runs the outbound command queue and sends email.
- Connection lifecycle is a state machine (chapter 6), and disconnect is one transaction.

## 5. Building block view
```mermaid
C4Container
  Person(p, "Practitioner")
  Container(web, "Web app", "React and TypeScript", "Roster, Hoje, record, thread screens in pt-PT")
  Container(api, "API service", "FastAPI", "Rules, scoping, boundary port")
  Container(wrk, "Worker", "Same codebase as the API", "Events in, commands out, email")
  ContainerDb(db, "Database", "PostgreSQL", "Platform data and projections")
  System_Ext(src, "Client-data source")
  System_Ext(mail, "Email service")
  Rel(p, web, "HTTPS")
  Rel(web, api, "JSON over HTTPS")
  Rel(api, db, "SQL")
  Rel(wrk, db, "SQL")
  Rel(wrk, src, "Boundary contract")
  Rel(src, api, "Inbound events")
  Rel(wrk, mail, "Send")
```
Components inside the API service (all `backend`; the web app is `frontend`):
| Component | Responsibility |
| --- | --- |
| Auth | Registration, sign-in, sessions, reset (FR-acct-001, 003) |
| Scoped access | The one path to client-scoped data; applies the connection and owner rule |
| Connections | Invitations and the connection state machine; purge on end |
| Roster and record | Read models for the roster, Hoje, timeline, trends |
| Messaging | Thread, unread state, outbound send with idempotency |
| Boundary port and adapters | `ClientDataSource` interface, `StubSource`, `RealSource` later, inbound event endpoint |
| Notifications | Email alerts, one per unread thread until read |

Trust boundaries: browser to API (authenticated), source to API (authenticated machine identity), API to database, platform to email provider.

Frontend: the web app is `frontend`. Its screens are specified in the [UX spec](../design/ux-spec.md).

## 6. Runtime view
### Connection lifecycle
```mermaid
stateDiagram-v2
  [*] --> Pending: practitioner creates invitation
  Pending --> Revoked: practitioner revokes
  Pending --> Expired: 14 days pass
  Pending --> Active: client confirms (no other active practitioner)
  Pending --> Refused: client has an active practitioner
  Active --> Ended: practitioner or client ends
  Ended --> Active: new invitation confirmed (FR-conn-011)
```
The invitation and the connection are separate entities. This diagram shows them together for reading. Invitation states: open, used, expired, revoked. Connection states: active, ended.

### Connect
```mermaid
sequenceDiagram
  participant P as Practitioner
  participant API
  participant S as Source
  P->>API: create invitation
  API->>S: publish_invitation(id, code, expires_at)
  API-->>P: link and code
  S->>API: invitation.confirmed(client_ref, consent_version)
  API->>API: check open, unexpired; check no active practitioner for client_ref
  API->>S: backfill(client_ref, since = confirmed_at)
  S->>API: day.summary and weight.entry events
  API-->>P: client appears on roster
```
If the client already has an active practitioner, the connection is not created, the invitation is marked refused, and both sides are told (FR-conn-006). The uniqueness of active connections per `client_ref` is a database constraint, so two concurrent confirmations cannot both succeed.

### Disconnect
Practitioner or source triggers it. In one transaction: connection `ended`; projection rows, inbound messages and queued payloads for that connection deleted; the practitioner's own sent messages and the context block kept; a ConnectionEvent written. From the moment it commits, every scoped read fails with the same response as "not found". A practitioner-triggered end also sends `end_connection` to the source. If that command fails it is retried, and the platform has already stopped serving data.

Order inside the transaction (as built in T3): row-level security shows client-scoped rows only while their connection is `active`, and this is checked per statement. The purge therefore deletes the projection rows and inbound messages and nulls the queued payloads first, and sets the connection to `ended` last. A delete issued after the status change affects no rows and leaves the data behind. `backend/app/db/rls.py` states this rule, and a security test pins it.

### Source outage
The record shows projection data and `last_synced_at` with a notice. Foods and portions need a live pull. If that fails, the day shows "detalhe indisponível", not an empty list.

## 7. Deployment view
Environments: local, a test environment, a demo environment (stub, synthetic data, labelled), production (real source only). Production refuses to start with the stub. Only synthetic data exists outside production (NFR-priv-001). All hosting is in an EU region. Provider and topology are decided in `setup`.

Whatever serves the built web app must send its content security policy as an HTTP header, including `frame-ancestors 'none'`, because the `<meta>` policy in the built `index.html` cannot set it. The API sets its own headers ([security design](../security/security-and-privacy.md#implemented-baseline-t5)).

## 8. Cross-cutting concepts
- **Data:** [data model](data-model.md). The platform owns practitioner-authored content, the projection copy is owned by the client app and purged on disconnect.
- **Identity and permissions:** one role, the practitioner. Rule: a practitioner may read client-scoped data only through an `active` connection they own. See the [security design](../security/security-and-privacy.md).
- **Data access (as built, T3):** two database roles. `pp_owner` owns the schema and runs migrations. `pp_app` is the only role the application connects as. It is not a superuser, has no `BYPASSRLS`, owns no table, cannot create roles, databases, schemas or temporary objects, and is not a member of `pp_owner`. When it opens a database connection, the application refuses a role that is a superuser, has `BYPASSRLS`, or owns (or is a member of the owner of) a table. Feature code gets a session only through `app.db.scoped.scoped_session(practitioner_id)`; the engine is private to `backend/app/db/`, and a static test enforces this. Every transaction that session begins runs `set_config('app.practitioner_id', <id>, true)` (the parameterised form of `SET LOCAL`), and returning a connection to the pool resets the setting. Row-level security is enabled and forced on every client-scoped table, so it binds the owner too. Its policies compare against `app_current_practitioner_id()`, which yields NULL when the setting is missing, empty or not a UUID: no setting means no rows (fail closed). Client-scoped tables use one reusable policy: rows are visible only through an `active` connection owned by the current practitioner. Repository helpers also filter by the practitioner themselves and return the same empty result for absent and foreign rows.
- **Errors:** denied, not-connected and not-found share one response for client-scoped resources. Source outage and "no data" are distinct states in the API and the UI.
- **Idempotency:** inbound by `event_id`, outbound by idempotency key.
- **i18n:** all UI text through message catalogs, pt-PT only now. Dates dd/mm/yyyy.
- **Observability:** structured logs with no message text or health values. Connection events as the audit trail.
- **Configuration:** the source adapter is chosen by configuration; secrets come from a secret store.

## 9. Architecture decisions
| ADR | Constrains | Status |
| --- | --- | --- |
| [0001 stack](../decisions/0001-application-stack.md) | Languages, deployables, database | Accepted |
| [0002 client-data boundary](../decisions/0002-client-data-boundary.md) | How client data enters, what is stored, the purge | Proposed |

## 10. Quality requirements
| SRS | Scenario | Mechanism | Verified by |
| --- | --- | --- | --- |
| FR-acct-002 | Practitioner A requests B's client | Scoped access layer plus row-level security; uniform not-found | AC-001, plus a test that queries bypass nothing |
| FR-conn-007 | Practitioner ends a connection | One transaction; reads check connection state every time | AC-004 |
| FR-record-009 | Source down | Projection with `last_synced_at`; distinct unavailable state | AC-009 |
| FR-cdata-005 | Swap stub for real source | Shared contract-test suite | AC-012 |
| NFR-perf-001 | 50 clients, 12 weeks | Read models indexed by connection and date | AC-015 |

## 11. Risks and open items
- **Stack not decided** (ADR 0001). Blocks scaffolding.
- **Kept sent messages** (DEC-012): decided kept, but not shown in M1. They need a purpose or a deletion path.
- **UX/UI design spec**: written, proposed ([ux-spec](../design/ux-spec.md)). It has not been tested with practitioners.
- **Ended list** (FR-roster-005): decided on 2026-12-15 to show connection dates and the context block only, since the client's name is purged.
- **Machine authentication** between source and platform is decided with the client-app owner.
- **MFA** is not in M1 (see the security design).

## 12. Glossary
Connection, invitation, projection, boundary, source: as defined in the SRS and ADR 0002. Hoje, Clientes, Planos, Biblioteca: surface names, kept in Portuguese.
