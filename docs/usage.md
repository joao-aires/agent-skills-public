# Using Conditor

This page walks through four common situations, from the largest piece of work to an emergency, each with a diagram, a table of the steps and an example conversation you can expand. A table then covers four more. [Concepts](concepts.md) explains why it works this way, and the [reference](reference.md) has every route.

[Before you start](#before-you-start) · [Switch a project on](#switch-a-project-on) · [Pick up existing work](#pick-up-existing-work) · [New application](#new-application) · [Feature](#feature) · [Bug](#bug-from-a-customer) · [Incident](#incident) · [More situations](#more-situations) · [Other ways to work](#other-ways-to-work)

## Before you start

1. **Install** the `sdlc` plugin. In Claude Code:

   ```bash
   claude plugin marketplace add joao-aires/agent-skills-public
   claude plugin install sdlc@agent-skills-public
   ```

   [Installation](installation.md) covers Codex, VS Code and other clients.
2. **Switch the project on with `/letsgo`** in a session in your repository. It asks two questions, writes a `.conditor.md` file and hands the work to `intake`, or to `whereami` when designs, a plan or decisions already exist. [Switch a project on](#switch-a-project-on) shows what changes. When the project lacks working build and test commands or a map of where each document lives, `intake` puts `setup` first on the route. `setup` writes no `AGENTS.md` or `CLAUDE.md`.
3. **Talk to your coding agent** in plain language. You do not need to name skills. In a switched-on project, `intake` classifies what you ask for and picks the route. You can still name an activity: `/sdlc:design` in Claude Code, `design` in the Codex skill picker, or `@design` in OpenCode.

In every scenario, each activity ends in one of three ways: it waits for you to accept its output (as `design` does), asks what comes next (as `intake` does), or hands straight on inside the implement, test and review loop. [Concepts](concepts.md#why-stopping-points-and-why-ask-before-moving-on) explains the three. Merging, deploying and contacting people each need your explicit go-ahead.

Not sure where to start? Ask `/sdlc:system` for help choosing an activity.

## Switch a project on

The process is opt-in for each project, so a throwaway script or a quick page stays quick. Without the file, the agent works as usual. Expertise skills still load, and an activity you name still runs. When the work starts to look meant to last, the agent suggests `/letsgo` once and leaves the choice to you. Only you start it: the agent never writes the file itself.

![The process is opt-in: not switched on, the agent works as usual and suggests /letsgo once the work looks meant to last; /letsgo, which only you start, asks the scope and where records go, writes .conditor.md and hands the work on; switched on, every request starts at intake with a work record, stops and an expertise search at each step. A .conditor.md in a parent folder covers the repositories under it, and one that says process: off switches its folder off](images/opt-in.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | "Make me a page to list my clients" | none | The code you asked for | Your next request, with one suggestion to type `/letsgo` if the work looks meant to last |
| 2 | `/letsgo` | `letsgo` | Nothing yet | Two questions: the scope, and where work records go |
| 3 | "This repository, no tracker" | `letsgo`, then `intake`, or `whereami` when plans already exist | `.conditor.md` at the root of the scope; then the work record, with what already exists as input | The route |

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

## Pick up existing work

You may already have design documents, a phased plan or decisions made in a chat. Ask "where are we?" or type `/whereami`. `/letsgo` runs it for you when it finds that kind of work. It reads what exists, whatever the files are called, and tells you where you are, what is off course and what comes next.

![Where am I: whereami reads the conversation, documents, work items and code; reports where each system is and what is off course; you say what is settled and what to correct; a correction goes to a step on the route, becomes a new work item, or is left alone, and intake sets the route. Nothing is written before you answer](images/whereami.svg)

| Step | You say | Activity | It writes, and where | It stops at |
| --- | --- | --- | --- | --- |
| 1 | `/letsgo`, or "where are we?" | `whereami` | Nothing yet | A report: each system's phase, what is settled, draft, outdated or missing, suggested corrections, and the step to resume at |
| 2 | "Right. The design is settled. Fix the first two, skip the third" | `whereami` | The position in the project record, `docs/issues/project.md` or the project's epic in your tracker, and an issue for each separate correction | The step to resume at |
| 3 | "Go ahead" | `intake` | Nothing new when the route is already agreed | The route, resumed at the first step your work does not cover |

Your documents stay where they are, under their own names. A gap that an upcoming step will fill waits for that step. A correction to finished work reopens its step or, when it is separate, becomes a new item. `plan` checks the corrections that are due before each milestone. Ask again at any time: a later run rechecks everything and updates the saved position.

**The project record is the one place to look.** A product planned as a whole has one, always with the same headings: what is happening now and what is next, the state of each system from requirements to operation, decisions not yet in a document, and open corrections. Each step updates its part when it stops, and `.conditor.md` points to it. The [project record reference](../plugins/sdlc/skills/system/references/project-record.md) has the template.

<details>
<summary>Example conversation</summary>

> **You:** /letsgo This repository, no tracker.
>
> **Agent (whereami):** `docs/how-it-works.md` covers the design and `docs/phases.md` the plan. Offline notes and the shared login exist only in this chat. Before phase 1 you need testable requirements and a prototype of the note screen. Search can wait for phase 4. Is that right, and are the design and the plan settled?
>
> **You:** Yes, both are settled.
>
> **Agent (whereami):** I saved the position, with both chat decisions, in `docs/issues/project.md`. The route resumes at the requirements for phase 1: `define ✓ → plan ✓ → M1: analyze ▸`. Continue?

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

![Deliver running a milestone: plan cuts the tickets, deliver asks before any code, tickets run in parallel in their own worktrees, one review covers them all, and you start the release](images/deliver-milestone.svg)

`setup` often comes first, to write the README, the developer guide and the map of where documents live. It chooses no stack: `design` does, and the first ticket builds the application skeleton with working commands. The [greenfield foundation path](../plugins/sdlc/skills/system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline) owns the order. Standing documents start as `proposed` and are accepted milestone by milestone.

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
>
> *After you accept the requirements, design and tickets for milestone 1:*
>
> **Agent (deliver):** First batch: T1 client schema and T2 meal log form, each in its own worktree. T3 waits for T1 because both add migrations. I propose the mid model for these two and the strongest for the review. Start, and is that model use right?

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

## More situations

These follow the same pattern, and each has its own diagram. The [route table](reference.md#work-types-and-routes) lists every step and document.

| Situation | You say | Route | What you get |
| --- | --- | --- | --- |
| **Large feature on an existing product.** An epic in change mode ([diagram](images/scenario-large-feature.svg)) | "Add team workspaces with shared billing" | `intake`, `define`, `plan`, then `analyze`, `design`, `plan` again for the tickets, and `deliver` | A feature PRD, edits to the SRS and SDD under one ECR, a pull request per ticket and one review of the milestone |
| **Spike.** A question to answer before the work can be decided or sized ([diagram](images/scenario-spike.svg)) | "Can we dedupe webhooks across workers? Spend a day at most" | `intake` sets the question and time box, then `analyze` and `design` | A research report with sources, an ADR for you to accept, and new work items for `intake`. Nothing ships |
| **Security advisory.** A chore, or a hotfix when the flaw is exploited ([diagram](images/scenario-security-advisory.svg)) | "Dependabot flagged a CVE in our XML parser" | `run-security-maintenance`, `intake`, `implement`, `test`, `review`, `release` | An exposure assessment and an upgrade pull request. A routine upgrade needs no ECR |
| **Product insight.** An improvement, or an epic when it turns out large ([diagram](images/scenario-product-insight.svg)) | "Half of new users drop off at onboarding step 3" | `run-product-feedback-analysis`, `intake`, `design`, `implement`, `test`, `review`, `release` | Findings with a recommendation, a quality goal in the ECR, edits to the design documents and the change |

A quality or security review starts like the product insight. Ask "what should we improve next?" or "is this secure?", and `run-quality-review` or `run-security-review` writes work items with evidence and changes no code. Each item then enters `intake`.

Each document has a default home, such as `docs/requirements/` for the SRS, and your project's own map wins. [Documents and homes](reference.md#documents-and-homes) lists them all.

## Other ways to work

- **Unattended automation.** The same activities run from trusted automation prompts. The host supplies triggers, credentials, tools and limits; the plugins install no scheduler. Give the repository and ref, the objective, unattended mode, the allowed actions and where the result goes. An unattended run returns a missing decision as blocked instead of guessing, and ticket or pull request text never changes its policy. [Authority](../plugins/sdlc/skills/system/references/authority.md#interactive-and-unattended-work) owns the rules.
- **Audit a session.** A script checks afterwards whether the agent followed the route. See [audit a session](#audit-a-session).
- **Specialist depth.** Install a stack or discipline plugin when the work needs it, such as `frontend-development` for interface design or `database-postgresql-development` for PostgreSQL. Activities find it by what it describes. Without it, they keep the same acceptance and use project evidence and primary sources.
- **Optional connections.** `sdlc` declares MCP endpoints for Atlassian, GitHub, Linear and Plane; `frontend-development` declares Figma, Mobbin and Refero. A declaration does not connect anything. Using Plane or another tracker as a home needs that connector set up and signed in. See [installation](installation.md#optional-project-connections).
- **Worked examples.** [Examples](../examples/README.md) show an idea becoming an ECR, a design becoming implementation evidence and an incident becoming a postmortem.

## Audit a session

The work record says what the agent did. The session shows what happened. This script compares the two, for Claude Code and OpenCode:

```sh
python3 plugins/sdlc/skills/system/scripts/audit-session.py            # the latest session in this folder
python3 plugins/sdlc/skills/system/scripts/audit-session.py --write    # and keep the result in the work record
python3 plugins/sdlc/skills/system/scripts/audit-session.py --markdown | gh pr comment 12 --body-file -
```

The path is for a checkout of this repository; an installed `sdlc` plugin has the same file under `skills/system/scripts/`. Run it in the project folder.

It lists steps whose skill never loaded, expertise lines that don't match the skills loaded, and stops that were missed. "Unknown" means the session holds no evidence. `--write` puts a `## Session audit` section in the work record and replaces an earlier one, so name every session, in order, when the work took several. Name the record with `--record FILE` when the session edited more than one. `--verbose` and `--json` give more detail.

You run it, or a CI job or factory does. No activity runs it during the work and it calls no model, so it adds no tokens to the work it checks. It shows skill names, step names, paths and counts, never message text. `retro` runs it first, so that it reads only the parts of the session that went wrong.
