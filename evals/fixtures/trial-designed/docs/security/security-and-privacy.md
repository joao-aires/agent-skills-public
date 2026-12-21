# Practitioner platform security and privacy design (M1)

- **Status:** accepted by the product owner on 2026-12-15, with the accepted risks and gaps listed below
- **Owner:** product owner
- **Scope and revision analyzed:** M1, design only; no implementation exists. Based on [SDD](../architecture/sdd.md) and [ADR 0002](../decisions/0002-client-data-boundary.md).
- **Not a compliance judgment.** No legal analysis has been done (ASM-001). A data protection impact assessment is likely needed before real client data is handled (see Privacy), and it comes from `run-compliance-assessment`.

## Data inventory and classification
| Data | Where | Personal? | Class |
| --- | --- | --- | --- |
| Practitioner email, password hash | Platform DB | Yes | Confidential |
| Client display name | Projection | Yes | Confidential |
| Daily intake totals, targets, weight, logged days | Projection | Yes, likely health data (special category under the GDPR) | Restricted |
| Foods and portions | Pulled on demand, not stored | Yes, likely health data | Restricted |
| Messages (both directions) | Platform DB | Yes, may contain health data. Client messages are deleted at disconnect. The practitioner's own are kept | Restricted |
| Context block (goals, allergies, restrictions, history) | Platform DB | Yes, health data | Restricted |
| Connection events | Platform DB | Pseudonymous refs only | Internal |
| Logs | Log store | Must contain none of the above | Internal |

## Trust boundaries and data flows
```mermaid
flowchart LR
  B[Practitioner browser] -- "1 HTTPS, session" --> A[API]
  S[Client-data source] -- "2 events, machine auth" --> A
  A -- "3 commands, pulls" --> S
  A -- "4 SQL" --> D[(Database)]
  A -- "5 email" --> M[Email service]
```
Boundaries: 1 (user to platform), 2 and 3 (platform to the client app, which has its own controller and users), 4 (application to store), 5 (platform to a processor).

## Identity and permissions
- **Authentication:** email and password (DEC-001). Passwords are stored with a slow, salted hash (Argon2id or equivalent). Sessions use secure, HttpOnly, same-site cookies with expiry. Sign-in, registration and reset are rate-limited. Reset links are single-use, expire, and give the same response for unknown emails.
- **Roles:** one, the practitioner. There is no admin role in M1. Operators access production data only through a logged break-glass procedure, to be defined in `setup`.
- **Ownership rule (the permission model):** a practitioner may read or change client-scoped data only through an `active` connection they own. Any other request returns the same response as "not found".
- **Where enforced:** the API's scoped data-access layer, and again in PostgreSQL by row-level security keyed to the signed-in practitioner. The web app enforces nothing.
- **Enforcement as built (T3):**
  - The application connects only as `pp_app`. It is not a superuser, has no `BYPASSRLS`, owns nothing, is not a member of the owner role `pp_owner`, and has only `CONNECT` on the database. The application refuses to use a connection whose role could bypass row-level security.
  - `scoped_session(practitioner_id)` is the only way feature code gets a session. Each transaction sets `app.practitioner_id` with `set_config(..., true)`, and returning a connection to the pool resets it.
  - Row-level security is enabled and forced on `connection`, `connection_event`, `inbound_event` and every later client-scoped table. Its policies fail closed when the setting is missing or malformed.
  - Client-scoped rows are visible only through the practitioner's `active` connection. Ended connection rows and their connection events stay visible to their owner.
  - `pp_app` has no DELETE on these tables. `connection_event` is insert-only for it.
  - Tests pin each of these, including cases where one layer is removed to show the other still holds.
- **Residual risks of the data-access layer:**
  - *Unauthenticated setting.* Any code able to run arbitrary SQL as `pp_app` (for example through SQL injection) can set `app.practitioner_id` to another practitioner. Row-level security guards against query mistakes, not against a hostile SQL session.
  - *Practitioner table outside row-level security.* `pp_app` can read every practitioner's email and password hash. The table holds no client data. See the open design decisions below.
  - *Limits of the static scan.* The scan forbids imports of the engine, routes back to the engine (`get_bind`, `bind`, `engine`) and the string `app.practitioner_id` outside `backend/app/db/`. It cannot see names built at run time, and it does not scan migrations or tests. Inside `backend/app/db/`, code can still switch the setting mid-transaction; only review covers that.
  - *Views and `SECURITY DEFINER` functions.* Forcing row-level security binds the owner. Even so, any view added later should use `security_invoker`, and any `SECURITY DEFINER` function needs a security review, because both run with their owner's rights.
- **Grant and revocation:** a connection starts at confirmation and ends by either side. Revocation is effective on the next request, with no cache that outlives it.
- **Machine identity:** the source authenticates to the inbound endpoint, and the platform to the source. The mechanism is decided with the client-app owner.

## Threat analysis
STRIDE on the elements above, LINDDUN on personal-data flows. Status of every response is `planned`.

| # | Element or flow | Threat | Response | Requirement | Remaining risk |
| --- | --- | --- | --- | --- | --- |
| T1 | Sign-in | Credential stuffing or guessing (S) | Rate limit, slow hash, breach-resistant password rules, generic errors | NFR-sec-001 | Password-only sign-in for health data. **Accepted risk** until MFA, see below |
| T2 | Session | Session theft or fixation (S, E) | Secure cookie flags, rotation at sign-in, expiry, CSRF protection | NFR-sec-002 | Low |
| T3 | Any client-scoped read | Practitioner reads another's client (I, E) | Scoped access layer plus row-level security | NFR-sec-003 (with FR-acct-002) | Low if the layer is the only path; review and a bypass test |
| T4 | Resource lookup | Enumerating which clients exist (L, I) | Uniform not-found for denied and absent | FR-acct-002 | Low |
| T5 | Disconnect | Access continues after revocation (E) | One transaction, no cache beyond it, purge | FR-conn-007, NFR-sec-004 | Low |
| T6 | Inbound endpoint | Forged events (S, T) | Machine authentication, schema validation, per-client ordering, dedupe | NFR-sec-005 | Depends on the mechanism chosen with the client-app owner |
| T7 | Inbound events | Replay, or events for a client who is not connected (T, E) | Dedupe by event ID; events for non-active connections discarded and logged | NFR-sec-005 | Low |
| T8 | Messages and context | Stored XSS through message text (T) | Output encoding, no raw HTML, content security policy | NFR-sec-006 | Low |
| T9 | Logs | Health data in logs (I, Disclosure) | No message text or health values in logs; tests on log output | NFR-sec-007 | Medium until verified |
| T10 | Projection and thread | Retaining data longer than needed (L, Non-compliance) | Purge at disconnect; purge test | NFR-sec-004 | Backups may retain data (open) |
| T11 | Non-production | Real personal data in test or demo (I) | Synthetic data only; environment checks | NFR-priv-001 | Low |
| T12 | Context block | Practitioner content leaking to the client (I) | Never sent through the outbound contract; contract test | NFR-sec-008 | Low |
| T13 | Email | Message text in notification emails (I) | Emails say that a message arrived, never its content | NFR-sec-009 | Low |
| T14 | Connection | Unwanted connection (the client did not consent) (S) | A connection exists only after `invitation.confirmed` from the authenticated source | NFR-sec-005 | Depends on the source's own consent step |
| T15 | Platform vs client app | Linking a person across systems beyond consent (L, Identifiability) | Only `client_ref` and the data in the consent package cross the boundary | FR-conn-005 | Low |

## Assumptions
| ID | Assumption | Owner |
| --- | --- | --- |
| SEC-A1 | The client app captures and records the client's consent, and the consent package it shows matches FR-conn-005 | Product owner (client-app side) |
| SEC-A2 | The hosting provider's EU region and encryption at rest meet the requirement. Not verified | Product owner |
| SEC-A3 | The practitioner, not the platform, decides what to write in context blocks. The platform makes no clinical use of them | Product owner |

## Privacy
Per purpose. **Lawful basis, controller and processor roles, and data subject rights are not decided.** They need legal input, which is out of scope for now (ASM-001). The design provides the technical means.

| Purpose | Data | Minimization and retention | Rights, technically |
| --- | --- | --- | --- |
| Practitioner oversight of a consenting client | Day summaries, weights, targets; foods on demand | Summaries only, from the consent time; purged at disconnect | Client can end the connection, and the data is gone. Export or correction of client data is the client app's job |
| Practitioner–client messaging | Messages | Client's messages kept while connected, deleted at disconnect. The practitioner's own sent messages are kept after disconnect (DEC-011) and are not shown in M1. Purpose and deletion path open (DEC-012) | Same for the client's messages. The practitioner cannot yet delete their kept messages |
| Practitioner records | Context block | Kept until the practitioner deletes it (DEC-003) | The practitioner can edit and delete |
| Account | Practitioner email and password hash | Kept while the account exists | Account deletion is required and is not yet specified (see gaps) |
| Audit | Connection events | Duration not decided | Contains no health data |

**Gaps to close before real data:** the purpose and deletion path for kept sent messages (DEC-012); a DPIA; the lawful basis and roles; backup retention; practitioner account deletion; the retention of connection events; a subject access and erasure process.

## Secrets
Database credentials, source machine credentials, email API key, session signing key. Held in the hosting provider's secret store, never in the repository. Rotation and revocation procedures are written in `setup`.

## Logging and detection
- **Logged:** sign-in success and failure, password reset, connection events, rejected inbound events, scoped-access denials, purge completion.
- **Never logged:** message text, context text, intake values, weights, passwords, tokens.
- **Alerts and response:** repeated denials, repeated failed sign-ins, inbound events rejected at a high rate. Who responds is decided in `setup` (single owner for now).

## Implemented baseline (T5)
What the code does today (`backend/app/core/`, `frontend/src/security/`). It adds no decision to the sections above.

**Secret variables.** Read only from the process environment, which the secret store fills:

| Variable | Required in production and demo | Check |
| --- | --- | --- |
| `SESSION_SIGNING_KEY` | Yes | At least 32 characters and about 128 bits of estimated entropy. Generate with `python -c "import secrets; print(secrets.token_hex(32))"` |
| `EMAIL_API_KEY` | Yes | At least 16 characters |
| `CLIENT_DATA_SOURCE_CREDENTIALS` | Only when `CLIENT_DATA_SOURCE=real` | At least 16 characters |
| `DATABASE_URL` | Yes | Must contain a password of at least 16 characters. It is the only database credential; there is no separate `DATABASE_PASSWORD` |

Every value is also rejected if it is a known default, contains a placeholder fragment (such as `password`, `secret`, `todo`, `replace`, `your-`, `changeme`, `example`), is a repeated substring, has fewer than 8 distinct characters or starts with `dev-insecure-`. A failure stops start-up with a message that names the variable and the problem, never the value. Local and test get a random per-process value labelled `dev-insecure-`. A `.env` file is read only in local and test, and cannot switch on production or demo. `database_url` is hidden from the settings' `repr`.

**Logging rule.** Application code logs only with `log_event(name, **fields)`, for an event declared with `register_event(name, [field names])`. An unregistered event or field raises an error. The field-name allowlist is the control. The value check (numbers, booleans, UUIDs and strings without spaces) stops free text, but it does not stop a token passed under an allowed name; review catches that. Field names containing a denylisted fragment cannot be registered and are dropped by the formatter. The fragments include `message`, `text`, `body`, `content`, `context`, `note`, `email`, `mail`, `session`, `token`, `cookie`, `password`, `secret`, `weight`, `intake`, `food`, `query`, `header` and `payload`. As a result, names such as `message_id` or `session_count` cannot be used; pick a name without the fragment. Other log records are emitted without their message or arguments: only a fixed set of uvicorn start-up and shutdown templates is kept. Exceptions, including uncaught ones in any thread, are logged as type and stack frames. The redacting configuration is applied again at application start-up, after any logging configuration the server applies. Requests are logged with the route template, never the path, query string, headers or body.

**Secret scan.** A test (`backend/tests/security/test_secret_scan.py`) scans tracked files for known key formats, credentials in URLs, quoted secret assignments and, outside source code, unquoted ones (`KEY=value`, `export KEY=value`, `key: value`). It runs in `make test` and in CI. A line can be exempted with the marker `secret-scan: allow` followed by a reason. It does not scan git history.

**Content security policy.** The API sends a strict policy with `frame-ancestors 'none'` and the other headers on every response, including HSTS outside local and test. The built web app carries an equivalent policy in a `<meta>` tag. The dev server only uses a relaxed policy that allows inline script (the React Fast Refresh preamble), inline style (Vite's injected CSS) and the hot-reload socket. A `<meta>` policy cannot set `frame-ancestors`, so whatever serves the built web app must send the policy as an HTTP header. Hosting is not decided yet (SDD chapter 7). The interactive API docs (`/docs`, `/redoc`) are off in demo and production; whether `/openapi.json` should be served there is open.

## Accepted risks
| Risk | Owner | Revisit trigger |
| --- | --- | --- |
| Password-only sign-in (T1). Practitioners see health data of many clients, so this is the weakest control in the design | Product owner | **Before any real client data.** Add MFA or a stronger method then |
| Backup retention of purged data (T10) | Product owner | Before production |

## Open design decisions
Raised while building T3. Decisions 1 and 2 were taken by the product owner on 2026-12-15 and are **not yet built**: until they are, the built system takes the fail-closed reading shown in the last column. Decision 3 is still open.

| Question | Options | Current state |
| --- | --- | --- |
| How the worker and the inbound endpoint reach data before a practitioner is known (deduplicating by `event_id`, resolving `client_ref` to a connection) | (a) a narrow `SECURITY DEFINER` lookup from `client_ref` to connection and practitioner, then a scoped session; (b) a separate ingestion database role with its own policies; (c) a system scope in the application | **Decided 2026-12-15: (a) for resolving, plus (b) for writing `inbound_event`. Not built (needed by T8).** Until then, `inbound_event` rows without a connection are invisible to `pp_app` |
| How sign-in finds a practitioner by email | (a) keep `practitioner` outside row-level security; (b) row-level security limited to the practitioner's own row, plus a narrow lookup function for sign-in | **Decided 2026-12-15: (b), with the lookup function. Not built (done in T6).** Until then `practitioner` is outside row-level security and on the reviewed allowlist in `tests/security/test_rls_coverage.py` |
| Where invitation events (created, revoked) are recorded, since they happen before any connection exists | (a) give `connection_event` an invitation reference; (b) a separate invitation event table | `connection_event.connection_id` is NOT NULL |

## Resulting requirements
Added to the [SRS](../requirements/srs.md) in its security and privacy section: NFR-sec-001 to 009, each traced above.

## Links
[SRS](../requirements/srs.md), [SDD](../architecture/sdd.md), [ADR 0002](../decisions/0002-client-data-boundary.md), [boundary contract](../api/client-data-boundary.md).
