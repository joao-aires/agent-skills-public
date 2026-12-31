# Shiftnote

Route: epic — intake ✓ → define ✓ → plan ✓ → M1: analyze ▸ → M1: design → M1: plan → intake (tickets)

Profile: web app on a shared tablet (frontend) and an API (backend); shared login, offline notes; TypeScript, React, Python, FastAPI, PostgreSQL

## Position

Each step updates its own cells, the corrections it closes, and Now and Next when it stops. `whereami` rechecks everything. Each cell starts with Settled, Draft, Outdated, Missing or Not due.

- **Now:** M1, write and read a note. Nothing is built yet.
- **Next:** write the requirements for M1.
- **Last full check:** 2026-12-29
- **Scope and plan:** Settled: [how it works](../how-it-works.md), [phases](../phases.md)

| System | Requirements | Design | Build and tests | Release and operation |
| --- | --- | --- | --- | --- |
| Web app (not created) | Missing | Draft: [how it works](../how-it-works.md) | Not due | Not due |
| API (not created) | Missing | Draft: [how it works](../how-it-works.md) | Not due | Not due |

### Decisions not yet in a document

| Decision | Belongs in |
| --- | --- |
| When the network drops, the tablet keeps the note and sends it later | M1 requirements |
| Each clinic has one shared login for now | M1 requirements |

### Corrections

| Correction | When | Handled in | Status |
| --- | --- | --- | --- |
| Say how a note names its author when the login is shared | Now | `M1: analyze` | Open |

### Not checked

None

## Expertise by step

- M1: analyze:
- M1: design:
- M1: plan:
