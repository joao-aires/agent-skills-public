# Use a React/TypeScript web app, a FastAPI service and PostgreSQL for the practitioner platform

- **Status:** accepted by the product owner on 2026-12-15 ("we're a Python shop")
- **Date:** 2026-12-15
- **Owner:** product owner
- **Supersedes / superseded by:** none

## Context
Greenfield: no code exists. The product is a desktop-first, responsive web app for a few dozen practitioners, in pt-PT, holding health-adjacent personal data under GDPR. It needs sign-in, forms, lists, a timeline with simple charts, a message thread with email notifications, and a boundary to a client app that exists elsewhere ([SRS](../requirements/srs.md), NFR-i18n-001, NFR-resp-001, FR-cdata-001).

Unknown: the team's languages and skills, and the client app's stack. Both would change the ranking below. The product owner owns both answers.

Forces: a small team, so few moving parts; strong relational integrity (connections, ownership, consent); data in the EU; an automated way to run the same acceptance checks against the stub and the real integration.

## Options considered
| Option | Optimizes | Sacrifices |
| --- | --- | --- |
| **A. Next.js (React, TypeScript) frontend + FastAPI (Python) API + PostgreSQL** | Clear split between UI and the rule-bearing backend; strong typing at the API boundary through a generated contract; matches the conventions already installed for this project (Python/FastAPI, React/Next.js, PostgreSQL) | Two languages and two deployables for a small team |
| **B. Full-stack TypeScript monolith (Next.js with server routes) + PostgreSQL** | One language and one deployable; least setup | Privacy-critical rules sit next to UI code, which makes isolation harder to keep honest; weaker separation for a backend that the real integration also talks to |
| **C. Server-rendered monolith (for example Django) + PostgreSQL, light JavaScript** | Fewest moving parts; sessions, forms, i18n and an admin come built in; fastest path for forms and lists | Timeline charts and a live-feeling message thread need more custom JavaScript; weaker fit if the team already works in TypeScript |

## Decision
**Option A**, with one change from the option as written: the frontend is **React with TypeScript**, not necessarily Next.js. The web app sits behind sign-in and has no pages that need server rendering, so a single-page app is enough. The build tool is chosen in `setup` (default: Vite). Backend: FastAPI (Python). Database: PostgreSQL, hosted in an EU region.

Chosen because the privacy-critical rules (ownership scoping, consent, disconnect purge) belong in one backend service behind a typed contract, and because the project's installed conventions cover this stack, which lowers setup cost. Option B is the runner-up if the team works only in TypeScript. Option C is the runner-up if the team prefers fewest moving parts and accepts more custom JavaScript for the timeline.

PostgreSQL is common to all options and is chosen for relational integrity and for row-level security as a second layer of isolation (see the [security design](../security/security-and-privacy.md)).

## Consequences
- Two deployables and two toolchains to build, test and run in CI.
- The practitioner HTTP API is a real contract, generated and checked in CI. The [client-data boundary](0002-client-data-boundary.md) lives in the backend only.
- Hosting provider, email provider and the exact versions are not decided here. They must be in an EU region and are decided during `setup`.
- Revisit if the team turns out not to use Python or TypeScript, or if the client app's stack suggests sharing code with it.

## Links
SRS: NFR-i18n-001, NFR-resp-001, FR-cdata-001, NFR-priv-001. [SDD](../architecture/sdd.md).
