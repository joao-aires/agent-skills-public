# Using Conditor

This page walks through eight common situations, from the largest piece of work to the smallest, then the work that operation starts. Each one has a diagram, a table of the steps, and an example conversation you can expand. [Concepts](concepts.md) explains why it works this way, and the [reference](reference.md) has every route.

[Before you start](#before-you-start) · [Switch a project on](#switch-a-project-on) · [New application](#new-application) · [Large feature](#large-feature-on-an-existing-product) · [Feature](#feature) · [Spike](#spike) · [Bug](#bug-from-a-customer) · [Incident](#incident) · [Security advisory](#security-advisory) · [Product insight](#product-insight) · [Where things live](#where-things-live)

## Before you start

1. **Install** the `sdlc` plugin. In Claude Code:

   ```bash
   claude plugin marketplace add joao-aires/agent-skills-public
   claude plugin install sdlc@agent-skills-public
   ```

   [Installation](installation.md) covers Codex, VS Code and other clients.
2. **Switch the project on with `/letsgo`** in a session in your repository. It asks two questions, writes a `.conditor.md` file and hands the work to `intake`. [Switch a project on](#switch-a-project-on) shows what changes. When the project lacks working build and test commands or a map of where each document lives, `intake` puts `setup` first on the route. `setup` writes no `AGENTS.md` or `CLAUDE.md`.
3. **Talk to your coding agent** in plain language. You do not need to name skills. In a switched-on project, `intake` classifies what you ask for and picks the route. You can still name an activity: `/sdlc:design` in Claude Code, `design` in the Codex skill picker, or `@design` in OpenCode.

In every scenario, each activity stops at its result, shows what it wrote and where, and asks before the next one starts. Merging, deploying and contacting people each need your explicit go-ahead.

Not sure where to start? Ask `/sdlc:system` for help choosing an activity.

## Switch a project on

The process is opt-in for each project, so a throwaway script or a quick page stays quick. Without the file, the agent works as usual. Expertise skills still load, and an activity you name still runs. When the work starts to look meant to last, the agent suggests `/letsgo` once and leaves the choice to you. Only you start it: the agent never writes the file itself.

![The process is opt-in: not switched on, the agent works as usual and suggests /letsgo once the work looks meant to last; /letsgo, which only you start, asks the scope and where records go, writes .conditor.md and hands the work to intake; switched on, every request starts at intake with a work record, stops and an expertise search at each step. A .conditor.md in a parent folder covers the repositories under it, and one that says process: off switches its folder off](images/opt-in.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "Make me a page to list my clients" | none | The code you asked for | Your next request, with one suggestion to type `/letsgo` if the work looks meant to last |
| 2 | `/letsgo` | `letsgo` | Nothing yet | Two questions: the scope, and where work records go |
| 3 | "This repository, no tracker" | `letsgo`, then `intake` | `.conditor.md` at the root of the scope; then the work record, with what already exists as input | The route |

The file says `process: on` and where work records go. It covers its folder and every folder under it, so one file in a parent folder covers several repositories. A `.conditor.md` that says `process: off`, which `/letsgo off` writes, switches its folder off again, including a subfolder of a switched-on parent. Commit the file so everyone who works in the repository gets the same process. Claude Code, OpenCode and Pi follow it from your next message; Cursor follows it from the next session.

<details>
<summary>Example conversation</summary>

> **You:** I'm starting a small invoicing app for my freelance work. I'll keep using it and deploy it on a VPS. Can you start with a page to add and list clients?
>
> **Agent:** I built the clients page in `invoicing/`, with a README that says how to run it. Since you'll keep and deploy this, you might want to type `/letsgo` to follow the full process from here.
>
> **You:** /letsgo
>
> **Agent (letsgo):** Two questions before I switch it on. Scope: this repository? Work records: is there a tracker, or should they go in `docs/issues/`?
>
> **You:** This repository, no tracker.
>
> **Agent (intake):** I wrote `.conditor.md` at the repository root. This is an epic in build mode: the clients page is recorded as an input, and the open questions are invoices, PDF export and sharing. I opened `docs/issues/0001-invoicing-app.md` with its route line. Continue to `define` for the PRD?

</details>

## New application

**Work type:** epic, build mode. A new product goes from a strategy bet to tickets: `plan` breaks each milestone into tickets and `deliver` runs them, in parallel where they do not collide.

![New application: strategy hands an epic to intake; define and plan set scope and milestones; each milestone is analyzed, designed and cut into tickets; deliver runs each ticket's implement and test in its own worktree, then one review covers the milestone before release](images/scenario-new-application.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "I want to build an app for nutritionists to track client progress" | `intake` | Classification: epic, build mode | The route, and a question: continue to `define`? |
| 2 | "Yes" | `define` | PRD in `docs/product/` | An accepted PRD |
| 3 | "Plan it" | `plan` | Rough milestones in the project plan, `docs/plan/` | Milestones with entry and exit criteria |
| 4 | "Start milestone 1" | `analyze` | SRS in `docs/requirements/srs.md` | Accepted requirements for the milestone |
| 5 | "Design it" | `design` | SDD in `docs/architecture/`, ADRs in `docs/decisions/`, API spec in `openapi/` and `docs/api/`, a clickable prototype of the web journeys and a contract probe of the API | A design and evidence you checked and accepted |
| 6 | "Are we ready?" | `plan` | Readiness answer and tickets in the tracker, with dependencies, parallel steps, tiers, checks and a rough cost | "Is this the right way to execute it?" |
| 7 | "Build milestone 1" | `deliver`, running each ticket's route: `intake`, `implement`, `test` | A first batch to start, with the model each tier uses, then a pull request and tracker status per ticket | Every ticket merged or blocked, one integrated `review`, and the question whether to release, with `/release` |
| 8 | `/release` | `release` | Release note | The release you authorized |

`plan` places each ticket in a step table at the earliest step its dependencies allow, with a capability tier and a check. `deliver` runs each step's tickets together, each on its own route:

![Deliver running a milestone, on the phase lanes: plan cuts the tickets, deliver asks before any code, then runs the tickets of each step together; each ticket is checked at intake and runs implement and test in its own worktree with a deep, standard or light capability tier, and a grader also checks R2 and R3 tickets; two tickets that change the same migration run in order; a ticket needing a design decision is blocked; one review covers the milestone and you start release with /release](images/deliver-milestone.svg)

Before the first ticket, `setup` lays the foundations: the repository layout, working commands and the developer guide. The [greenfield foundation path](../plugins/sdlc/skills/system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline) owns the order. Standing documents start as `proposed` and are accepted milestone by milestone.

<details>
<summary>Example conversation</summary>

> **You:** I want to build an app where nutritionists track their clients' progress between visits.
>
> **Agent (intake):** This is an epic in build mode: a new product with no accepted documents yet. Route: define, plan, then analyze, design and plan for each milestone. I opened the epic's issue, `docs/issues/meal-planner.md`, with the route line `Route: epic — intake ✓ → define ▸ → plan`; the PRD and project plan will be linked from it. Continue to `define`, or change something?
>
> **You:** Continue.
>
> **Agent (define):** Two questions change the outcome. Do clients log their own data, or only the nutritionist? Is this web only? I'll assume a small practice of up to 50 clients and say so in the PRD.
>
> **You:** Clients log meals on mobile web. Nutritionists review on desktop.
>
> **Agent (define):** I wrote the PRD to `docs/product/prd.md`: audience, problem, success signal (weekly active clients), scope, non-goals and three milestones. First slice: client meal log with nutritionist review. Continue to `plan`, or change something?
>
> **You:** Plan it.
>
> **Agent (plan):** Milestones are in `docs/plan/project-plan.md` with entry and exit criteria. Milestone 1 needs its requirements and design first. Continue to `analyze` for milestone 1?

</details>

## Large feature on an existing product

**Work type:** epic, change mode. A big feature lands on a product whose documents are already accepted. One feature-level ECR tracks the whole feature.

![Large feature: intake classifies an epic in change mode; define writes the feature PRD; analyze and design edit the standing documents under one feature ECR; plan cuts tickets; deliver runs each on its own route, and one review covers the milestone before release](images/scenario-large-feature.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "Add team workspaces with shared billing" | `intake` | Classification: epic, change mode | The route |
| 2 | "Go on" | `define` | A feature PRD, or a section of the PRD | An accepted feature PRD |
| 3 | "Plan it" | `plan` | Rough milestones in the project plan | Milestones |
| 4 | "Analyze it" | `analyze` | Edits to the SRS in place; the feature-level ECR in `docs/changes/` lists them | Accepted requirement changes |
| 5 | "Design it" | `design` | Edits to the SDD and API spec in place; an ADR for each real decision | An accepted design |
| 6 | "Cut the tickets" | `plan` | Tickets that cite SRS IDs and SDD sections | A readiness answer and tickets |
| 7 | "Build them" | `deliver`, running each ticket's route: `intake`, `implement`, `test` | A pull request and tracker status per ticket | Every ticket merged or blocked, one integrated `review`, and a question before `release` |

<details>
<summary>Example conversation</summary>

> **You:** We need team workspaces: several users sharing one subscription.
>
> **Agent (intake):** This is an epic in change mode. The PRD, SRS and SDD already cover accounts and billing, so the work edits them rather than starting new ones. Continue to `define`?
>
> **You:** Yes.
>
> **Agent (define):** I added a "Team workspaces" section to `docs/product/prd.md`: who it is for, the success signal and what is out of scope (per-seat pricing). Continue to `plan`, or change something?
>
> **You:** Skip ahead. Analyze and design it.
>
> **Agent (analyze):** I edited `docs/requirements/srs.md`: added REQ-ACC-14 to REQ-ACC-19 and changed REQ-BIL-03. The feature ECR at `docs/changes/0042-team-workspaces.md` lists each edit. Continue to `design`?
>
> **Agent (design):** I edited SDD §5.2 (added WorkspaceService) and the billing API spec, wrote ADR 0012 on who owns the subscription, and updated the prototype at `prototypes/team-workspaces/` with the invite flow. Click through it: should an invited user land in the workspace or on a welcome page? I recommend the workspace. Once you accept, continue to `plan` to cut the tickets?
>
> **You:** Yes, and then build them.
>
> **Agent (plan):** Five tickets are in the tracker and the project plan, each with a capability tier and a check. T1 and T3 both add migrations, so T3 waits for T1; the rest run in two parallel steps, roughly half a day of agent time. Is this the right way to execute it?
>
> **You:** Go.
>
> **Agent (deliver):** First batch: T1 workspace schema (standard, CI), T2 invite screen (standard, CI) and T4 seat count on the invoice (deep, CI plus a grader, R3), each in its own worktree under `.worktrees/`. T3 follows T1 because of the shared migration. This host lets me set the model per subagent, so I propose the small model for light work, the mid model for the standard tickets and the strongest model for T4 and every review. Leaving all of them on the default subagent model, which this host reports as the small one, would cost less but risks rework on T4. Start, and is that model use right?

</details>

## Feature

**Work type:** feature, change mode. A feature small enough for one ticket. There is no `define` or `plan`.

![Feature: intake, analyze and design edit the SRS and SDD in place under the ECR, then implement, test, review and release](images/scenario-feature.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "Let users share a saved search read-only" | `intake` | Classification: feature, change mode, R1; the ECR opened with its route line | The route |
| 2 | "Go on" | `analyze` | SRS edit in place; the ECR's requirements section | Agreed behavior and acceptance |
| 3 | "Go on" | `design` | SDD edit in place; the ECR's design section | A recorded decision |
| 4 | "Build it" | `implement`, `test`, `review` | Code, tests and a pull request | A pushed change with green checks and settled review comments |
| 5 | "Release it" | `release` | Release note | The release you authorized |

<details>
<summary>Example conversation</summary>

> **You:** Users want to share a saved search with a colleague, read-only.
>
> **Agent (intake):** This is a feature in change mode, risk tier R1: it changes behavior inside one component and touches no stored data model. I opened the ECR, `docs/changes/0012-shared-search.md`, with `Route: feature — intake ✓ → analyze ▸ → design → implement → test → review → release`. Continue to `analyze`?
>
> **You:** Yes.
>
> **Agent (analyze):** Added REQ-SRCH-08 (shared link, read-only, revocable) to `docs/requirements/srs.md` and its delta to the ECR, whose route line now reads `analyze ▸ proposed`. Should an expired link return 404 or a sign-in page?
>
> **You:** Sign-in page.
>
> **Agent (design):** SDD §6.3 now describes the share token. No new ADR: the token follows ADR 0004. Continue to `implement`?
>
> **You:** Build it, and open a pull request. Don't merge.
>
> **Agent (implement, test, review):** Pushed `feat/shared-search` with tests; CI is green and the review found one issue, now fixed. The ECR lists the SRS and SDD edits. Continue to `release`, or change something?

</details>

## Spike

**Work type:** spike. A question needs an answer before the work can be decided or sized. Nothing ships.

![Spike: intake sets the question and time box, analysis frames the options and sources, design writes a research report and an ADR, and new work items go back to intake](images/scenario-spike.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "Can we dedupe webhooks across workers?" | `intake` | The question and a time box | The route |
| 2 | "Go on" | `analyze` | The question, the options and the sources that decide | Options worth testing |
| 3 | "Go on" | `design` | A research report with its sources, an ADR in `docs/decisions/` (proposed or accepted) and the work items, without being asked; a design section or prototype when the answer needs one | The ADR, accepted on your answer |
| 4 | — | `intake` | New work items from the ADR, always | Each item's own route |

<details>
<summary>Example conversation</summary>

> **You:** Our webhook consumer processes some events twice after a restart. Can we dedupe across workers? Spend no more than a day.
>
> **Agent (intake):** This is a spike with a one-day time box. Question: which durable store gives one-time processing across restarts and workers? I opened the spike's issue, `docs/issues/webhook-dedupe.md`, with its route line ending `→ intake`. Continue to `analyze`?
>
> **Agent (design):** I compared an in-process map, SQLite and the existing Postgres against their documentation and a local probe; the research report with the sources is in `docs/research/webhook-dedupe.md`, linked from the spike's issue, whose route line reads `design ▸ proposed`. ADR 0015 in `docs/decisions/` (proposed) recommends a receipt table in Postgres and raises two work items: the receipt table and a retry test. Accept the ADR and send the items to `intake`?

</details>

## Bug from a customer

**Work type:** bug. A support report becomes a fix with a regression test. There is no `plan`.

![Bug from a customer: a support report goes through intake, light analysis and design checks, fix with a regression test, test, review and release, with no plan](images/scenario-bug.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "A customer says exports are empty since Monday" | `intake` | Classification: bug, R1, with the light checks: the violated requirement and "no design impact"; the issue opened with its route line | The route |
| 2 | "Fix it" | `fix`, `test`, `review` | A reproduction, the fix, a regression test and a pull request; the root cause in the issue | A verified repair |
| 3 | "Release it" | `release` | Release note | The release you authorized |

If the light check finds that the "bug" asks for behavior nobody specified, `intake` reclassifies it as a feature and returns the new route.

<details>
<summary>Example conversation</summary>

> **You:** Support ticket: exports have been empty since Monday's release.
>
> **Agent (intake):** This is a bug, R1. It violates REQ-EXP-02 (exports include every row in the chosen range), and the repair changes no design decision. Both checks and the route are in the issue, `docs/issues/0031-empty-exports.md`: `Route: bug — intake ✓ → analyze (checked) → design (checked) → fix ▸ → test → review → release`. Continue to `fix`?
>
> **Agent (fix, test, review):** Reproduced: exports with a date filter return no rows, because the filter compared local time with UTC. I fixed it and added a regression test that failed before the fix. The pull request is pushed and green. Continue to `release`?

</details>

## Incident

**Work type:** incident, then a hotfix. Restore the service first, then learn from it.

![Incident: an alert goes to incident response, a hotfix ships, then the postmortem sends the backfilled record and follow-ups through intake](images/scenario-incident.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "Checkout is returning 500s" | `run-incident-response` | Incident record in the incident tool | Service restored, or an escalation |
| 2 | "Ship the hotfix" | `fix`, `test` (smoke tests), `review`, `release` | The hotfix issue, its pull request and the release | A reviewed, verified hotfix release |
| 3 | "Run the postmortem" | `run-postmortem` | Postmortem in the operations or documentation home | Accepted causes and actions |
| 4 | — | `intake` | The backfilled ECR and follow-up work items | Each follow-up's own route |

<details>
<summary>Example conversation</summary>

> **You:** Alert: checkout is returning 500s for about 30% of requests.
>
> **Agent (run-incident-response):** Impact started at 14:02, after the 13:58 deploy. Rolling back needs deploy authority. Do you grant it?
>
> **You:** Yes, roll back.
>
> **Agent (run-incident-response):** Rolled back. Errors are back to baseline. The incident record has the timeline. The cause is a null tax region; continue with a hotfix?
>
> **Agent (run-postmortem):** The postmortem is written, with three actions. Send them to `intake` with the backfilled ECR?

</details>

## Security advisory

**Work type:** chore, or a hotfix when the flaw is exploited. A routine upgrade needs no ECR.

![Security advisory: security maintenance assesses exposure, and the routine upgrade goes through intake as a chore with no ECR](images/scenario-security-advisory.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "Dependabot flagged a CVE in our XML parser" | `run-security-maintenance` | Exposure assessment | Exposed or not, and how urgent |
| 2 | "Go on" | `intake` | Classification: chore, R0 | The route |
| 3 | "Upgrade it" | `implement`, `test`, `review` | Upgrade pull request | A pushed change with green checks |
| 4 | "Release it" | `release` | Release note | The release you authorized |

<details>
<summary>Example conversation</summary>

> **You:** The scanner flagged CVE-2026-1234 in our XML parser.
>
> **Agent (run-security-maintenance):** We parse only our own config files with it, never user input, so exposure is low. A patch release fixes it. This is a routine upgrade: a chore, R0. Continue to `intake`?
>
> **Agent (implement, test, review):** Upgraded the parser to the patch release. Tests and checks are green. Continue to `release`?

</details>

## Product insight

**Work type:** improvement. A product signal becomes a change. If it turns out large, `intake` reroutes it to `define` as an epic.

A quality or security review starts the same route. Ask "what should we improve next?" or "is this secure?" and `run-quality-review` or `run-security-review` takes step 1: it writes work items with the evidence, a quality goal or threat, and a suggested work type, and changes no code. Each item then enters `intake` at step 2.

![Product insight: analytics feed product feedback analysis, intake classifies an improvement, a light analysis sets the quality goal, design edits the UX spec and SDD, and the improvement ships](images/scenario-product-insight.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "Half of new users drop off at onboarding step 3" | `run-product-feedback-analysis` | Product feedback analysis in the engineering workspace | Findings and a recommended next decision |
| 2 | "Act on it" | `intake` | Classification: improvement, R1, with the light check: the quality goal in the ECR | The route |
| 3 | "Go on" | `design` | Edits to the UX/UI design spec and the SDD | A recorded decision |
| 4 | "Build it" | `implement`, `test`, `review` | Pull request | A verified change |
| 5 | "Release it" | `release` | Release note | The release you authorized |

<details>
<summary>Example conversation</summary>

> **You:** Analytics show half of new users drop off at onboarding step 3.
>
> **Agent (run-product-feedback-analysis):** Step 3 asks for a payment method before users see any value. Session recordings and three support tickets agree. I recommend moving payment after the first project. Send it to `intake` as an improvement?
>
> **Agent (intake):** This is an improvement, R1. Quality goal, in the ECR: step-3 completion from 50% to 70% within four weeks. Continue to `design`?
>
> **Agent (design):** I updated the onboarding flow in the UX/UI design spec and SDD §4.1. Continue to `implement`?

</details>

## Where things live

Each document has a default home: a workspace or tracker when the project has one, otherwise a repository folder such as `docs/requirements/` for the SRS or `docs/issues/` for issues. `setup` writes your project's own map, and that map wins. The [reference](reference.md#documents-and-homes) lists every document type with its home, and [artifact homes](../plugins/sdlc/skills/artifacts/references/homes.md) explains how a home is resolved.

The map lives in `docs/README.md` or `docs/artifact-homes.md`, linked from the README. `setup` writes it there and never into `AGENTS.md`, `CLAUDE.md` or another agent instruction file; it leaves an existing instruction file as it is unless you ask. A missing map is a gap in the project's foundations, not permission to pick an arbitrary path.

## Other ways to work

- **Unattended automation.** The same activities run from trusted automation prompts. The host supplies triggers, credentials, tools and limits; the plugins install no scheduler. Give the repository and ref, the objective, unattended mode, the allowed actions and where the result goes. An unattended run returns a missing decision as blocked instead of guessing, and ticket or pull request text never changes its policy. [Authority](../plugins/sdlc/skills/system/references/authority.md#interactive-and-unattended-work) owns the rules.
- **Audit a session.** To check afterwards whether the agent followed the route, run `python3 plugins/sdlc/skills/system/scripts/audit-session.py SESSION` from a checkout, or the same file in the installed plugin. `SESSION` is a Claude Code transcript or session id, or an OpenCode session id. It compares the session with its work record and lists steps whose skill never loaded, expertise lines that don't match the skills loaded, and stops that were missed; "unknown" means the session holds no evidence. It only reads, calls no model and prints no message text. Add `--record FILE` to name the work record and `--verbose` to see every step.
- **Specialist depth.** Install a stack or discipline plugin when the work needs it, such as `frontend-development` for interface design or `database-postgresql-development` for PostgreSQL. Activities find it by what it describes. Without it, they keep the same acceptance and use project evidence and primary sources.
- **Optional connections.** `sdlc` declares MCP endpoints for Atlassian, GitHub, Linear and Plane; `frontend-development` declares Figma, Mobbin and Refero. A declaration does not connect anything. Using Plane or another tracker as a home needs that connector set up and signed in. See [installation](installation.md#optional-project-connections).
- **Worked examples.** [Examples](../examples/README.md) show an idea becoming an ECR, a design becoming implementation evidence and an incident becoming a postmortem.
