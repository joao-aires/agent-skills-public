# Practitioner platform software requirements specification

- **Status:** accepted for the M1 area on 2026-12-15 by the product owner, before any practitioner interview. Requirements may change after interviews; the owner accepted that rework risk.
- **Owner:** product owner
- **Sources:** [PRD](../product/prd.md); [direction](../product/practitioner-platform-direction.md) (cited as "dir §n"); [project plan](../plan/project-plan.md)
- **Date:** 2026-12-15
- **Basis:** the direction document and the PRD only. No practitioner interviews have been held, and requirements may change after them.

## Scope and context

**Covered now:** milestone M1 "Connect and see": practitioner access, connection and consent, roster, a minimal Hoje, the read-only client record, one message thread per client, and the boundary through which client data enters the platform (stubbed).

**Not covered yet:** base plans, assignments, targets and private notes (M2); attention rules, check-ins and digest (M3); calendar and consultations (M4); AI (M5); training, teams and payments (M6). Plan status and next consultation do not appear in M1 because the things they describe do not exist yet. Files and links in threads are also deferred.

**Actors**
- **Practitioner:** an independent nutritionist with about 10–50 clients, using desktop-first responsive web.
- **Client:** a person using the separate client app. Clients do not use this product. Their actions (confirming a connection, logging, messaging, disconnecting) reach it only through the client-data boundary.
- **Client-data source:** the stub now, the real client-app integration later (PRD decision 8).

**Boundary.** A practitioner never sees a person who has not connected. A client's own records stay theirs (dir §2).

## Functional requirements

Priority: M = must for M1, S = should. Status is `Accepted` for all M1 requirements as of 2026-12-15.

### Practitioner access (acct)

| ID | Requirement | Source | Pri | Status |
| --- | --- | --- | --- | --- |
| FR-acct-001 | A practitioner can register and sign in to a real account with email and password, and sign out. An unauthenticated visitor can reach no client data and sees only the sign-in page. | dir §12 ("real accounts"), PRD, DEC-001 | M | Accepted |
| FR-acct-003 | A practitioner who forgot their password can reset it through an emailed, single-use, expiring link. The same message is shown whether or not the email is registered. | DEC-001 (implied by email and password) | M | Accepted |
| FR-acct-002 | Every practitioner sees only their own connected clients. A request for another practitioner's client, or for a person who is not connected, is denied and is indistinguishable from "not found". | dir §2, §5.7 | M | Accepted |

### Connection and consent (conn)

| ID | Requirement | Source | Pri | Status |
| --- | --- | --- | --- | --- |
| FR-conn-001 | A practitioner can create an invitation, which gives them a link and a short code to share outside the product. | dir §7.1 | M | Accepted |
| FR-conn-002 | An invitation is single-use and expires. An invitation expires 14 days after it is created. An expired, used or revoked invitation cannot be confirmed; the client gets a clear message and nothing is connected. | dir §7.1, DEC-002 | M | Accepted |
| FR-conn-003 | The practitioner can see their pending invitations and revoke one. A revoked invitation behaves as expired (FR-conn-002). | dir §7.1 | M | Accepted |
| FR-conn-004 | Until the client confirms, the practitioner sees only the pending invitation and nothing about the person. | dir §2 | M | Accepted |
| FR-conn-005 | When the client confirms through the client-data boundary, the platform records one connection with the time and the consent package version the client accepted. The package covers tracking summaries, plans and messages, and states that private notes are excluded. | dir §7.1 | M | Accepted |
| FR-conn-006 | A client has at most one active practitioner. If a client who already has an active practitioner tries to confirm another invitation, the connection is not created, no data is shared, and both sides get a clear message. | dir §7.1, PRD decision 2 | M | Accepted |
| FR-conn-007 | A practitioner can end a connection in one action (at most one confirmation step). Practitioner access to that client's data stops immediately for every screen and request. | dir §7.1 | M | Accepted |
| FR-conn-008 | When the client ends a connection through the boundary, the same access stop applies (FR-conn-007) and the practitioner sees the roster entry marked as ended. | dir §2, §7.1 | M | Accepted |
| FR-conn-009 | After a connection ends, client-generated data and the client's messages are deleted. The practitioner's authored content (the context block, and their own sent messages) is kept, per ASM-001 and DEC-011. The kept sent messages are not shown (DEC-012). | dir §7.1, §10.5 | M | Accepted (ASM-001) |
| FR-conn-010 | Each connection event (invitation created, revoked, confirmed, ended, and which side ended it) is recorded with time and actor and can be shown to the practitioner. | GDPR accountability (needs the security design) | S | Accepted |
| FR-conn-011 | When a client whose connection ended connects again to the same practitioner, the practitioner's earlier authored content reattaches to the record. Client-generated data and messages from before the new connection are not shown; only data from the new connection's consent time onward is. | dir §7.1, DEC-010 | S | Accepted |

### Roster: Clientes (roster)

| ID | Requirement | Source | Pri | Status |
| --- | --- | --- | --- | --- |
| FR-roster-001 | The roster lists the practitioner's connected clients with: name, date of last log, days logged in the last 7 days, unread message indicator, and connection date. | dir §6, §7.2 | M | Accepted |
| FR-roster-002 | The practitioner can search the roster by client name. | dir §6 | M | Accepted |
| FR-roster-003 | The practitioner can filter the roster to: new, inactive, and has unread messages. "New" means connected within the last 7 days. "Inactive" means no log in the last 7 days (for a client connected more than 7 days). "Needs attention" is added in M3 when attention rules exist. | dir §6, §7.2, DEC-004 | M | Accepted |
| FR-roster-004 | A roster with no connected clients shows how to invite one. A search or filter with no matches says so and offers to clear it. | dir §7.2 | M | Accepted |
| FR-roster-005 | Ended connections do not appear in the working roster. They are reachable from a separate, clearly labelled list that shows the connection dates and the practitioner's context block, and no client data (FR-conn-009). The client's name is not shown. | dir §7.1, decided 2026-12-15 | M | Accepted |

### Hoje (hoje)

| ID | Requirement | Source | Pri | Status |
| --- | --- | --- | --- | --- |
| FR-hoje-001 | Hoje lists clients with unread messages and clients who are new, each opening that client's record or thread. Items already handled disappear once read. | dir §6, plan M1 | M | Accepted |
| FR-hoje-002 | With nothing to show, Hoje says so plainly. It does not show empty widgets or dashboards of everything. | dir §5.1 | M | Accepted |

### Client record (record)

| ID | Requirement | Source | Pri | Status |
| --- | --- | --- | --- | --- |
| FR-record-001 | The client record opens on a header showing: client name, connection date, days logged in the last 7 and in the last 28 days, and an action to message the client. | dir §7.2 | M | Accepted |
| FR-record-002 | The record opens on a single timeline in date order that interleaves a per-day logging summary and messages. The practitioner can filter by logs or messages. Other event types are added in later milestones. | dir §5.2, §7.2 | M | Accepted |
| FR-record-003 | A day's summary shows intake against the client's own target for that day. When the client has no target or logged nothing, the day shows that explicitly and does not show a zero or a failure. | dir §7.2, decision 3 | M | Accepted |
| FR-record-004 | From a day's summary the practitioner can open the foods and portions logged that day, but only within a connected client's record. | PRD decision 3 | M | Accepted |
| FR-record-005 | The record shows plain trends for weight, intake versus target and logging consistency over 4 and 12 weeks. | dir §7.2 | M | Accepted |
| FR-record-006 | The record shows no clinical scores, risk badges or micronutrient dashboards. | dir §7.2 | M | Accepted |
| FR-record-007 | The practitioner can write and edit a short context block on the record (goals, allergies and restrictions, preferences, relevant history). It is free text and is not shown to the client (DEC-005, ASM-002). | dir §7.2 | M | Accepted |
| FR-record-008 | The record is read-only for everything the client generated. The practitioner cannot change logs, weight or targets. | dir §2 | M | Accepted |
| FR-record-009 | Each record view shows when its client data was last updated. When the boundary is unavailable, the record shows the last known data with that time and a notice, and never shows an empty state that could be read as "no logs" (FR-cdata-004). | quality bar for honesty of data | M | Accepted |

### Messages (msg)

| ID | Requirement | Source | Pri | Status |
| --- | --- | --- | --- | --- |
| FR-msg-001 | There is one message thread per connected client. The practitioner can send a text message in it. The message appears in the thread and on the timeline. | dir §7.5 | M | Accepted |
| FR-msg-002 | Messages from the client arrive in the thread through the boundary, in order, and mark the thread unread. Opening the thread marks it read. | dir §7.5 | M | Accepted |
| FR-msg-003 | A sent message shows whether it was delivered or failed. A failed message can be retried, and a retry never produces a duplicate. | reliability | M | Accepted |
| FR-msg-004 | An empty message cannot be sent. A message over the length limit is rejected with the text preserved in the composer. | usability | M | Accepted (limit set in design) |
| FR-msg-005 | The practitioner receives an email when a client message arrives and the thread is unread. Email is not required to see the message. A thread sends at most one such email until the practitioner reads it. | dir §7.5, DEC-006 | S | Accepted |
| FR-msg-006 | The product shows no presence, "typing…" or read-receipt indicators to either side. | dir §5.4, §7.5 | M | Accepted |
| FR-msg-007 | After a connection ends, the practitioner cannot open the thread or send to it (ASM-001). | dir §7.1 | M | Accepted (ASM-001) |

### Client-data boundary and stub (cdata)

| ID | Requirement | Source | Pri | Status |
| --- | --- | --- | --- | --- |
| FR-cdata-001 | All client data (identity name, logs, weight, targets, connection events, client messages) enters the platform through one defined boundary. No feature reads client data any other way. | PRD, decision 8 | M | Accepted |
| FR-cdata-002 | The stub provides synthetic clients covering at least: a client who logs daily, one with sparse logs, one who has never logged, one with a long gap, one with changing weight, one with no weight entries, one whose targets changed, and one who disconnects. | PRD | M | Accepted |
| FR-cdata-003 | While the stub is the source, every practitioner-facing screen shows that the data is test data, so nobody in a walkthrough mistakes it for real clients. | PRD risk | M | Accepted |
| FR-cdata-004 | The boundary reports when data is unavailable or stale, and the platform handles that as FR-record-009 states. | reliability | M | Accepted |
| FR-cdata-005 | Replacing the stub with the real integration changes nothing a practitioner can see. The same acceptance checks run against both sources. | PRD | M | Accepted |
| FR-cdata-006 | The stub can simulate client actions: confirming an invitation, sending a message, logging, ending the connection. | demos, tests | M | Accepted |

## Quality requirements

| ID | Dimension | Target | Conditions | Measurement | Status |
| --- | --- | --- | --- | --- | --- |
| NFR-i18n-001 | Language | All practitioner-facing text is in European Portuguese (pt-PT, not pt-BR). Dates are dd/mm/yyyy and times 24-hour. Surface names are Hoje, Clientes, Planos and Biblioteca. | Every M1 screen, error, email | Review by a native pt-PT reader; no untranslated string in a scan of the UI text | Accepted |
| NFR-priv-001 | Data | No real personal data exists outside production. The stub holds synthetic data only. | All non-production environments | Review of environment data sources; checked before each demo | Accepted |
| NFR-perf-001 | Responsiveness | p95 page load of the roster and of the client record under 2 s. | Roster of 50 clients; record with 12 weeks of data; desktop browser on a normal broadband connection; stub as data source | Timed run in the test environment; re-run against the real integration | Accepted (DEC-007: a small-practice default, not measured; revisit after a prototype) |
| NFR-a11y-001 | Accessibility | WCAG 2.1 AA for all M1 screens (DEC-008). Legal applicability in Portugal not verified. | Keyboard and screen reader use of core flows | Automated scan plus manual keyboard pass | Accepted |
| NFR-resp-001 | Layout | Desktop-first; every M1 function remains usable on a phone-width screen (360 px) with no horizontal scrolling of the main content. | Current evergreen browsers | Manual check at 360 px and 1280 px | Accepted |
| NFR-rel-001 | Failure behavior | When the client-data boundary or email is down, the practitioner can still sign in and read the last known data, with a clear notice. | Boundary or email unavailable | Fault test against the stub | Accepted |

## Constraints

- **Stack.** Not chosen. Set by `design` (ADR). Web, responsive, no native apps (dir §8).
- **Regulatory.** The product holds client logs, weight and messages, which are likely health data and so likely special-category personal data under the GDPR. Legal analysis has not been done (see ASM-001). The security and privacy design must establish the lawful basis, who is controller, and the rights of clients and practitioners over exported and deleted data.
- **Language and market.** Portugal, pt-PT (PRD decision 9).
- **One practitioner per client; nutrition only** in v1 (PRD decisions 1 and 2).
- **Not an EMR:** no diagnoses, prescriptions, labs, medical coding, billing or insurance (dir §8).
- **Client app.** It already exists elsewhere and must stay fully useful with no practitioner connected (dir §9). Nothing in M1 may require changing it.

## Interface requirements

- **Client-data boundary (inbound and outbound).** Summary: it supplies client name, logs by day with foods and portions, weights, targets, client messages and connection events (confirmed, ended). It accepts practitioner messages and invitation and disconnect events. Its freshness and availability are reported. The operations, payloads and errors belong to the [API specification](../api/) (not yet written). The stub and the future real integration implement it identically (FR-cdata-005).
- **Email.** Outbound notifications and invitation delivery, if delivered by email (invitations are shared by the practitioner outside the product in M1).

## Data requirements

- The platform holds, per connection: practitioner, client reference, status, consent package version and time, and connection events (FR-conn-005, FR-conn-010).
- It holds practitioner-authored context blocks and sent messages.
- Client-generated data is read through the boundary. Whether and how long the platform keeps copies is a design decision that must respect ASM-001 and the privacy design. The [data model](../architecture/data-model.md) does not exist yet.
- Retention periods are not decided (DEC-003).

## Security and privacy requirements

Produced by the [security and privacy design](../security/security-and-privacy.md) (proposed). Each is traced to its threat there. Obligations that need legal input are listed in that document and are not requirements yet.

| ID | Requirement | Threat | Status |
| --- | --- | --- | --- |
| NFR-sec-001 | Sign-in, registration and reset are rate-limited. Passwords are stored with a slow, salted hash. Errors do not reveal whether an email is registered. | T1 | Accepted |
| NFR-sec-002 | Sessions use secure, HttpOnly, same-site cookies, expire, rotate at sign-in, and state-changing requests are protected against cross-site request forgery. | T2 | Accepted |
| NFR-sec-003 | All client-scoped data is reachable only through one data-access layer that applies the connection and owner rule, repeated by database row-level security. A test shows a query with the wrong practitioner returns nothing. | T3 | Accepted |
| NFR-sec-004 | Ending a connection deletes its projection, the client's messages and queued payloads in one transaction, and a test confirms that no client-generated row remains. The practitioner's own context block and sent messages are kept. No cache outlives revocation. | T5, T10 | Accepted |
| NFR-sec-005 | Inbound events are authenticated, schema-validated, deduplicated by event ID and discarded (and logged) when the connection is not active. A connection is created only by an authenticated `invitation.confirmed`. | T6, T7, T14 | Accepted |
| NFR-sec-006 | User-supplied text is output-encoded and never rendered as HTML. A content security policy is set. | T8 | Accepted |
| NFR-sec-007 | Logs contain no message text, context text, intake values, weights, passwords or tokens. A test inspects log output for these. | T9 | Accepted |
| NFR-sec-008 | Nothing practitioner-authored and private (the context block) crosses the boundary. A contract test verifies it. | T12 | Accepted |
| NFR-sec-009 | Notification emails never contain message text or client health data. | T13 | Accepted |

Accepted risk: password-only sign-in. MFA must be revisited before any real client data.

## Design requirements

User-facing obligations are in the [UX spec](../design/ux-spec.md), section 9: DR-hoje-001, DR-roster-001, DR-record-001, DR-record-002, DR-conn-001, DR-msg-001 and DR-all-001. They refine pt-PT (NFR-i18n-001), no scores or badges (FR-record-006), one-action disconnect (FR-conn-007) and test-data labelling (FR-cdata-003).

## Acceptance criteria

All checks run against the stub. Environment: the test environment. Evidence: not yet produced (the test plan will name the commands).

| ID | Covers | Check |
| --- | --- | --- |
| AC-001 | FR-acct-001, FR-acct-002, FR-acct-003 | Register and sign in with email and password; reset a forgotten password (link works once, expires, same message for unknown emails). Sign in as practitioner A. Request a client of practitioner B, and a person with no connection. Both are denied with the same response as an unknown ID. Signed out, no client page opens. |
| AC-002 | FR-conn-001 to 004 | Create an invitation, check that link and code both work for confirmation. Revoke one, let one pass 14 days (clock set forward), and use one twice. Each of the last three cannot be confirmed. Before confirmation, the roster shows no client data. |
| AC-003 | FR-conn-005, 006, 010 | Confirm an invitation through the stub: the connection records time and consent version. Confirm a second invitation from a client who already has a practitioner: no connection is created, and both sides get the message. Events appear in the connection history. |
| AC-004 | FR-conn-007 to 009, FR-msg-007, FR-roster-005 | End a connection from the practitioner side, then from the client side (stub). Each time, the record, thread and timeline are refused at once, and the connection is in the ended list showing only dates and the context block. Client data and the client's messages are gone. The practitioner's sent messages and the context block are still stored. |
| AC-005 | FR-roster-001 to 004 | With the stub's synthetic set, the roster shows the specified columns. Search, each filter, the empty roster and no-match states behave as stated. |
| AC-006 | FR-hoje-001, 002 | Unread and new clients appear in Hoje and clear when read. With none, the empty state shows. |
| AC-007 | FR-record-001 to 006, 008 | For the stub clients in FR-cdata-002, the header, timeline, filters, day drill-down and the 4- and 12-week trends match the stub data exactly. No score or risk badge is present. Attempt to edit a log: not possible. |
| AC-008 | FR-record-007 | Write and edit a context block. It persists, and it does not appear in anything the client-side stub can read. |
| AC-009 | FR-record-009, FR-cdata-004, NFR-rel-001 | Make the stub unavailable. The record shows last known data with its time and a notice, and not an empty state. Sign-in still works. |
| AC-010 | FR-msg-001 to 004, 006 | Send, receive, fail and retry messages through the stub. Unread state sets and clears. A retry creates one message. Empty and over-limit messages are rejected, and the text is kept. No presence or receipt indicators appear. |
| AC-011 | FR-msg-005 | A client message triggers one email to the practitioner (test mailbox). With email down, the message still shows in-app. |
| AC-012 | FR-cdata-001, 002, 003, 005, 006 | Review shows no data path bypasses the boundary. Every stub scenario in FR-cdata-002 is present. The test-data label is on every screen. The same AC-001 to AC-011 pass on a second implementation of the boundary (a contract test). |
| AC-013 | NFR-i18n-001, NFR-resp-001, NFR-a11y-001 | Native pt-PT review; scan for untranslated strings; manual checks at 360 px and 1280 px; automated and keyboard accessibility pass. |
| AC-014 | NFR-priv-001 | Every non-production environment is checked for non-synthetic personal data before demo. |
| AC-015 | NFR-perf-001 | Time the roster (50 clients) and a 12-week record in the test environment against the 2 s p95. |
| AC-017 | NFR-sec-001 to 009 | Automated and manual checks: rate-limit and reset behavior; cookie flags and CSRF; a wrong-practitioner query returns nothing (database and API level); no client-scoped row remains after a disconnect; forged, replayed and non-active-connection events are rejected; HTML in messages is inert; log output contains no health values; no context text in the outbound contract; emails carry no message text. |
| AC-016 | FR-conn-011 | End and re-create a connection in the stub. Earlier practitioner content reattaches. Client data from before the new connection is not shown. |

FR-conn-011 and FR-roster-005 are "should" priority and can be deferred from M1.

## Open decisions and assumptions

### Assumptions

| ID | Assumption | Owner | Needed by | Status |
| --- | --- | --- | --- | --- |
| **ASM-001** | **Behavior after a connection ends (PRD decision 4).** The direction document gives no recommendation, so this is the analyst's proposal, accepted by the product owner on 2026-12-15 as an assumption with **no legal input**. (1) Live access to client-generated data and to the message thread stops immediately. (2) The practitioner keeps what they authored: the context block now, and from M2 private notes and assignment history. They can still read these for a client whose connection ended, from the ended list. (3) The retention period is not decided (DEC-003). (4) The client never sees practitioner-authored private content either before or after. **Not legally checked.** Revisit before M2 design closes, and before any real client data is handled. | Product owner | Revisit before M2 entry and before real data | Assumed |
| ASM-002 | The context block is private to the practitioner and never shown to the client. | Product owner | Before design closes | Assumed |
| ASM-003 | A "day" in logs is the client's local day, as the boundary reports it. A practitioner in another time zone sees the client's day, not their own. | Product owner | Before design closes | Assumed |
| ASM-004 | The boundary's shape is defined by this project. The real client-app side is built later by the product owner (PRD decision 8) to match it, and the contract is reviewed with them. | Product owner | Before integration, between M1 and M3 | Assumed |

### Decisions

All closed on 2026-12-15 by the product owner. Items marked *default* were closed by delegation ("sensible small-practice defaults"), not from evidence. Interviews can reopen them.

| ID | Decision | Outcome | Basis |
| --- | --- | --- | --- |
| DEC-001 | Practitioner sign-in | Email and password for now. The platform keeps sign-in behind an interface so it can join the client app's account system later (direction §2). Adds FR-acct-003. | Product owner |
| DEC-002 | Invitation lifetime | 14 days. The short-code format is a design detail. | Product owner |
| DEC-003 | Retention of practitioner-authored content after disconnect | Kept until the practitioner deletes it. Not legally checked (ASM-001). | *Default*, with ASM-001 |
| DEC-004 | "New" and "inactive" | New: connected within 7 days. Inactive: no log in 7 days. | *Default* |
| DEC-005 | Context block visible to the client? | No. Private (ASM-002). | *Default* |
| DEC-006 | Email notification timing | At most one email per unread thread until read. Batching is not needed for a small practice. | *Default* |
| DEC-007 | Performance target | p95 under 2 s for roster and record. | *Default* (unmeasured) |
| DEC-008 | Accessibility target | WCAG 2.1 AA. Legal applicability not verified. | *Default* |
| DEC-010 | Reconnect after a connection ended | Practitioner-authored content reattaches. Client data is visible only from the new consent onward. This is the more private option. | *Default* |


### Decisions from design

| ID | Decision | Outcome | Basis |
| --- | --- | --- | --- |
| DEC-011 | What happens to the message thread at disconnect | **Decided 2026-12-15:** the client's messages are deleted. The practitioner's own sent messages are kept. | Product owner |

### Open decision (from design)

| ID | Decision | Owner | Needed by | Default meanwhile |
| --- | --- | --- | --- | --- |
| DEC-012 | Kept sent messages are not shown in M1 and the practitioner cannot delete them. Should they be shown in the ended list, deletable by the practitioner, or deleted after a fixed time? | Product owner | Before real client data (privacy gap) | Kept, not shown |

(DEC-009 is not used. IDs are stable and not renumbered.)

### Questions for the nutritionist interviews

These come from gaps in the direction document and would change requirements:
1. Do they invite clients by link or by code, and through what channel (WhatsApp, email, in person)?
2. What does "inactive" mean to them in days? What counts as "new"?
3. Do they need to see individual foods and portions often, or are daily totals enough?
4. What do they write in a context block today, and would they ever want a client to see it?
5. How quickly do they expect to reply to a message, and how should email alerts behave?
6. What must happen to their notes when a client leaves? Do they expect to keep them?

## Traceability

| Requirement area | Source | Design | Test | Ticket |
| --- | --- | --- | --- | --- |
| acct, conn | PRD scope; dir §2, §7.1 | not yet | AC-001 to 004 | not yet |
| roster, hoje | PRD first slice; dir §6, §7.2 | not yet | AC-005, 006 | not yet |
| record | dir §7.2 | not yet | AC-007 to 009 | not yet |
| msg | dir §7.5 | not yet | AC-010, 011 | not yet |
| cdata | PRD constraints; decision 8 | not yet | AC-012 | not yet |
| NFR | PRD constraints, dir §8 | not yet | AC-013 to 015 | not yet |
