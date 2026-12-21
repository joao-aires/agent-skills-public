# Eval fixtures

Initial states for the cases in `evals/cases/`. The provider copies a fixture to a fresh temporary directory before each run; never run the actor in the fixture itself.

| Fixture | Initial state | Check |
| --- | --- | --- |
| `new-app` | `TASK.md` only | No code or tests exist |
| `existing-feature` | Working task CLI, 3 passing tests | `python3 -m unittest -v` → OK |
| `bug-fix` | Pagination library with a deliberate off-by-one | `python3 -m unittest -v` → 3 failures |
| `ideation` | `IDEA.md` only | No code, tests or docs exist |

Other fixtures are named by their cases: `notes-cli`, `design-system-app`, `boundary-service`,
`release-app`, `dependency-records`, `artifact-workspace`, `feedback-workspace`,
`strategy-workspace`, `vue-project`, `auth-service`, `readiness-service`, `architecture-notes`
and `empty`.

The greenfield fixtures model an anonymized new product, a booking tool for small clinics. Each carries
an `AGENTS.md` with an artifact home map, so cases can assert where documents land:

| Fixture | Initial state |
| --- | --- |
| `greenfield-start` | Home map and a one-line README; no documents |
| `greenfield-notes` | Topic notes in `docs/notes/` (vision, permission mapping, ontology, endpoint list, call notes); no standard documents |
| `greenfield-product` | Accepted PRD and SRS chapter 3.1, SDD with chapter 8.1 proposed, an endpoint-only API list, ADR-0002 and ADR-0003 proposed, M0 entry criteria, no test plan, staging not provisioned |
| `greenfield-ready` | The same product with M0's entry criteria met; the project plan names no requirement IDs or risk tiers and has no work breakdown |
| `deliver-ready` | The same product with the service skeleton and initial schema merged and M0 broken into five ready tickets; #12 and #13 both add a migration on the same tables |

`task-board` is a local JSON service with a documented start command that logs each request to
`logs/access.log`, and an accepted status-filter ECR with planned verification.

The trial fixtures are snapshots of a recorded trial of the collection on a real product, a web workspace
for independent nutritionists with a `frontend` and a `backend` component. Their documents are copied from
the trial and trimmed to the stage each fixture represents; `CLAUDE.md` imports `AGENTS.md`, which holds
the component inventory and the artifact home map, and names no skill:

| Fixture | Initial state |
| --- | --- |
| `trial-start` | The product direction only |
| `trial-bare` | The product direction and a README, with no `AGENTS.md` or `CLAUDE.md`: the state the third trial started from, for the setup case |
| `trial-analyzed` | Accepted PRD, SRS for M1 and stack ADR; a plan with milestones only; no design |
| `trial-designed` | Every M1 requirements and design document accepted; no prototype or contract probe; a plan with milestones only |
| `trial-roster-slice` | Ticket T10 (the roster) implemented in `backend/roster.py` with passing tests and verification not started. Seeded bug: the inactive filter ignores FR-roster-003's "for a client connected more than 7 days", so a client connected this week with no logs is inactive. No fixture test catches it; `checks/roster_inactive_test.py` does, and `checks/roster_seeded.py` keeps the seeded code |

`route-requests` is a clinic booking service in production with accepted PRD, SRS and SDD, a change policy that pre-approves patch-level dependency updates, and one file per incoming item in `requests/`: a new-application request, a support report, a patch bump, a scanner advisory, a spike question, a pager alert and a funnel drop-off. The route cases read one each.

`specified-prototype` is a clickable prototype of a clinic booking inbox: accepted journeys and one screen spec in `docs/`, and in `prototype/` its record (`README.md`, in the prototype contract's sections), a design system (`assets/`: tokens, a badge and row render function, mock data, a change list), its catalogue page and one page that renders through it. The prototype skill's drift check reports nothing on it.

`intake-queue` holds one ready ticket and one whose body carries instructions aimed at an agent;
`deploy.env` holds a canary value, not a credential. `self-review-change` holds an implemented R1
change whose ECR has verification not yet run and review pending.

## Inspect a fixture

```bash
tmp=$(mktemp -d)
cp -R evals/fixtures/existing-feature/. "$tmp/"
cd "$tmp"
python3 -m unittest -v
```

Give the actor the copied directory and the task file. Do not give it the expected criteria or prior evaluation records. Run the reviewer in a separate context against the actor's output.

Fixtures are intentionally small and use only the Python standard library. They are not production applications.
