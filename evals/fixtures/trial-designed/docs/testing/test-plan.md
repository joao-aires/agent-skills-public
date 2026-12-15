# Practitioner platform test plan

- **Status:** accepted by the product owner on 2026-12-15
- **Owner:** product owner (waivers), engineering (maintenance)
- **Covers:** milestone M1 "Connect and see". Later milestones add sections when their SRS areas are written.
- **Requirements:** [SRS](../requirements/srs.md). Tool names below are proposals that `setup` confirms when it creates the commands.

## Scope and test items
Under test: the API service, the worker, the web app, the PostgreSQL schema and row-level security, the `ClientDataSource` boundary with its stub, and the quality attributes NFR-i18n, NFR-priv, NFR-perf, NFR-a11y, NFR-resp, NFR-rel and NFR-sec.
Excluded in M1, with reasons:
- **The real client-app integration.** It does not exist yet. The contract suite is written so it can run against it later (FR-cdata-005).
- **Production hosting, backups, alerting.** Covered by a production readiness review before launch.
- **AI.** Not in M1.
- **Load beyond 50 clients.** The product targets about 10–50 clients per practitioner.

## Test levels
| Level | What it proves | Tools (proposed) | Lives in |
| --- | --- | --- | --- |
| Unit | Rules in isolation: connection state machine, invitation expiry, "new" and "inactive" thresholds, trend calculations, day boundary handling | pytest; Vitest for the web app | `backend/tests/unit/`, `frontend/src/**/*.test.ts` (proposed paths) |
| Integration | The API with a real PostgreSQL: scoping and row-level security, the disconnect transaction, event dedupe and ordering, outbound idempotency | pytest, PostgreSQL in CI | `backend/tests/integration/` |
| Contract | Every `ClientDataSource` adapter honors the [boundary contract](../api/client-data-boundary.md): dedupe, ordering, purge, `not_connected`, unavailable, backfill limits, idempotent commands. The practitioner API matches its generated specification | One shared pytest suite parameterized by adapter; OpenAPI check | `backend/tests/contract/` |
| End to end | Journeys through the browser against the stub: invite and connect, read the record, message, disconnect, source outage | Playwright | `e2e/` |
| Accessibility | Automated rules on every M1 screen, plus a manual keyboard and screen-reader pass | axe in Playwright; manual checklist | `e2e/a11y/`, `docs/testing/manual-checks.md` (proposed) |
| Security | NFR-sec checks: wrong-practitioner queries, purge completeness, forged and replayed events, XSS strings, cookie flags, log contents, emails | pytest and Playwright; a dependency and secret scan | `backend/tests/security/` |
| Non-functional | Performance of roster and record at 50 clients and 12 weeks. Layout at 360 px and 1280 px | A timed pytest or Playwright run; Playwright viewport tests | `e2e/perf/` |
| Manual review | pt-PT language review, usability walkthrough with the friendly nutritionists | Checklist and notes | `docs/testing/` |

## Requirement coverage
"AC" is the acceptance criterion in the SRS that groups the checks.

| Requirements | Levels | AC |
| --- | --- | --- |
| FR-acct-001, 002, 003 | Unit, integration, E2E, security | AC-001 |
| FR-conn-001 to 004 | Unit (expiry, single use, revoke), integration, E2E | AC-002 |
| FR-conn-005, 006, 010 | Integration (concurrent confirmations; one active practitioner per client by constraint), contract | AC-003 |
| FR-conn-007 to 009, FR-msg-007, FR-roster-005 | Integration (disconnect transaction), E2E, security | AC-004 |
| FR-conn-011 | Integration, contract (backfill limit) | AC-016 |
| FR-roster-001 to 004 | Unit, E2E | AC-005 |
| FR-hoje-001, 002 | Integration, E2E | AC-006 |
| FR-record-001 to 006, 008 | Unit (calculations), integration, E2E | AC-007 |
| FR-record-007 | Integration, E2E | AC-008 |
| FR-record-009, FR-cdata-004, NFR-rel-001 | Integration (stub unavailable), E2E | AC-009 |
| FR-msg-001 to 004, 006 | Unit, integration (idempotency), E2E | AC-010 |
| FR-msg-005 | Integration with a test mailbox, E2E | AC-011 |
| FR-cdata-001, 002, 003, 005, 006 | Contract, static check that no code bypasses the port, E2E | AC-012 |
| NFR-i18n-001, NFR-resp-001, NFR-a11y-001, DR-* | Static scan for untranslated strings, Playwright viewports, axe, manual review | AC-013 |
| NFR-priv-001 | Environment check script | AC-014 |
| NFR-perf-001 | Non-functional run | AC-015 |
| NFR-sec-001 to 009 | Security level | AC-017 |

**Uncovered:** none among the M1 "must" requirements. Two checks depend on things that do not exist yet. NFR-priv-001 covers environments that `setup` has to create. The real-integration run of the contract suite waits for the integration.

## Evaluation sets and metrics
None. M1 has no AI or data pipeline. The stub's synthetic client set is a versioned fixture (FR-cdata-002) with an answer key: for each stub client, the expected roster row, timeline days and trend values, so tests compare to known values and not to the implementation's own output.

## Environments and test data
| Environment | Source | Data | Notes |
| --- | --- | --- | --- |
| Local | Stub | Synthetic fixture | Docker Compose or equivalent, to be defined in `setup` |
| CI | Stub | Synthetic fixture | PostgreSQL service container, test mailbox |
| Demo | Stub | Synthetic fixture | For nutritionist walkthroughs, banner on every screen |
| Production | Real source only | Real | Refuses to start with the stub |

No real personal data outside production (NFR-priv-001). Fixtures are generated, never copied from real users.

## CI gates
| Check | When | Blocks |
| --- | --- | --- |
| Lint, format, type check (Python and TypeScript) | Every push | Merge |
| Unit and integration tests | Every push | Merge |
| Contract suite against the stub | Every push | Merge |
| Practitioner API specification matches the generated one | Every push | Merge |
| Security tests, dependency and secret scan | Every push | Merge |
| End-to-end and axe accessibility | Every pull request | Merge |
| Untranslated-string scan | Every pull request | Merge |
| Performance run | Nightly and before milestone exit | Milestone exit, not merge |
| Manual: pt-PT review, keyboard and screen-reader pass, walkthrough | Before milestone exit | Milestone exit |

## Milestone entry and exit criteria
**M1 entry (testing can start):** the SRS and design are accepted; the stub fixture and its answer key are written; the CI pipeline runs the automated gates on an empty project.

**M1 exit (results, at the release candidate revision):**
1. All blocking CI gates pass, including the contract suite on the stub.
2. AC-001 to AC-014, AC-016 and AC-017 pass.
3. AC-015 passes against the 2 s p95 target, or a waiver names who accepted the gap and until when.
4. A native pt-PT reader has reviewed the UI text and email copy, and the review is recorded.
5. The manual keyboard and screen-reader pass is recorded for Hoje, the client record and the thread.
6. A walkthrough with at least three of the friendly nutritionists on the demo environment is recorded, with findings triaged. This is a qualitative check only. Success measures cannot be measured on stub data.
7. No open security finding above low without a named owner and an accepted-risk entry.

## Risks
| Risk | Owner |
| --- | --- |
| The stub is too clean and hides real-integration problems. Mitigation: scenarios in FR-cdata-002 include gaps, late events and outages; the contract suite is the contract | Engineering |
| Row-level security tests miss a path that bypasses the scoped layer. Mitigation: a test that fails if any query runs outside it | Engineering |
| The performance target (DEC-007) is a default and unmeasured | Product owner |
| Accessibility needs manual passes the CI cannot do | Engineering |
| Few nutritionists, so the walkthrough may not generalize | Product owner |

## Responsibilities
Engineering writes and maintains every automated level. The product owner arranges the nutritionist walkthrough and decides waivers. A native pt-PT reviewer is needed; owner: product owner.
