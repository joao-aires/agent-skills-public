# Work types: what kind of work was asked for, and its route

This reference classifies a request into a work type and gives the route that type follows: which activities run, at what depth, and which records they write. Read it when `intake` classifies a request, when an activity needs the depth its route sets, when a new product starts from an idea, or when a signal from operation has to become work.

Three concepts describe any piece of work:

- An **activity** says what is done, such as `analyze`, `implement` or `run-postmortem`.
- An **artifact** says what is written and where. Standing documents (PRD, SRS, SDD, API specification, ADRs, security and privacy design, test plan, project plan) are the baseline and the system of record, each in the one home `setup` records. Change records, chiefly the ECR, say what changed and why.
- A **work type** says what kind of work was asked for. It selects the **route**: which activities run, at what depth, and which artifacts they create or update.

Two modifiers set the depth inside a route: the **mode** (build a baseline or change one) and the **risk tier** (R0 to R3).

```text
request → intake: work type, mode, risk tier → route → activities → create or update artifacts
        → release → operation produces signals → new requests
```

The tables below are generated from [`work-types.json`](work-types.json) by `python scripts/work_types.py --write`; change the data, not the tables.

## Choose the work type

`intake` classifies every request, from a one-line bug to a new application, and states the route in one line before any work starts. `plan` gives each work item it cuts a work type the same way. Ask these questions in order and take the first yes. Only the epic question is about size; a small change users can see is still a feature.

| # | Question | If yes |
| --- | --- | --- |
| 1 | Is the service down or degraded now? | `incident`: restore it first. An incident is not a change. |
| 2 | Does a live problem need a change shipped now, before the usual route? | `hotfix`: repair, test and review fast and ship before the usual route; `fix` opens its issue, and intake backfills the ECR afterwards. |
| 3 | Must a question be answered before the work can be decided or sized, such as "should we use X or Y? don't build it yet"? | `spike`: the answer is a document, and nothing ships. |
| 4 | Is it too large for one ticket: a new product, a new area, or an initiative that needs milestones? | `epic` |
| 5 | Does behavior differ from an accepted requirement, or from the intended behavior it rests on? | `bug`. A report asking for behavior nobody specified is not a bug: go on to 6. |
| 6 | Can users or callers do something new or different afterwards, however small? | `feature` |
| 7 | Is the behavior the same but better: faster, more reliable, more secure, easier to maintain or to use? | `improvement` |
| 8 | Otherwise: nothing users or callers see changes, as for a dependency update, configuration, tooling, build and CI, or a scheduled rotation | `chore` |

A dependency update is a chore while callers see nothing change. A major version that changes behavior callers see is an improvement, or a feature when it adds something new. A project that pre-approves certain chores, such as patch updates with passing checks, gives them risk tier R0.

### Where the names come from

The names follow the vocabulary agile teams already use in their trackers, so a ticket reads the same in the tracker and in the route:

- **Feature, bug and chore** are the story types of Pivotal Tracker, and the same split as Conventional Commits' `feat`, `fix` and its no-behavior-change types (`chore`, `build`, `ci`). The question that separates them is whether users or callers see a change, not how big it is.
- **Epic** is the agile name for a body of work split into stories, and **spike** comes from Extreme Programming; SAFe calls a spike an exploration enabler.
- **Improvement** is Jira's issue type for making existing behavior better, kept apart from new features.
- **Hotfix** is the Git-flow name for a change shipped straight to production.
- **Incident** keeps its ITIL meaning: restoring a service, not changing it.

ITIL's standard, normal and emergency changes are approval classes, not kinds of work: here the [risk tier](../../intake/SKILL.md#risk-tiers) decides the approval, and a hotfix is the emergency path. The `standard_term` of each type in [`work-types.json`](work-types.json) names the matching ISO/IEC 14764 maintenance category or practice term.

An open question about quality or security, such as "what should we improve next?" or "is this secure?", is not yet an improvement: `run-quality-review` or `run-security-review` answers it with work items, which come back to intake. A request that already names the change and its goal, such as "harden this endpoint against account enumeration", is an improvement now.

When a light check finds real impact, such as a bug that turns out to need a new requirement, intake reclassifies the request and returns the new route. Tickets that `plan` cut from an epic arrive citing requirement IDs and design sections, and pass quickly.

## Mode: build or change a baseline

The mode follows one question: do accepted documents already cover this area? A document the user settled in a [saved position](../../whereami/SKILL.md#save-the-answer) counts as accepted, whatever its name or format.

- **Build.** No accepted document covers it. Elicit and specify, and write or extend the standing documents: the PRD, the SRS, the SDD with its C4 views, the API specification, ADRs, the security and privacy design. They start `proposed` and are accepted milestone by milestone.
- **Change.** Accepted documents cover it. Run an impact analysis: find which requirement IDs and which design views or interfaces are added or changed, edit those documents in place in the same pull request as the code, and list each edit in the ECR, for example "SDD §5.2: added NotificationService between Booking and Email". An ECR is required whenever change mode edits a standing document; by default it lives in `docs/changes/`. Create a new document only for something genuinely new: an ADR for a real decision, a UI prototype, an API specification for a new service. There is no separate architecture diff: the Git diff is exact, and the ECR is its readable summary.
- **Light check.** The route asks only for confirmation. A light check is not a separate step: `intake` makes every light check at its own stop, without loading the light step's activity, and records "no requirement impact" or "no design impact" in the work record, so a reviewer can see it was checked. For a bug, it names the requirement the behavior violates and checks the design impact; inside `deliver`, a ticket's `intake` confirms that the requirement IDs and design sections it cites still hold. The route keeps the light step, drawn as a hollow stop, so the phase it checks stays visible. The first step of a route always loads its activity.

The route sets the depth for each phase; the mode decides whether that depth writes new documents or edits existing ones.

## Routes

<!-- BEGIN GENERATED: work-type-routes -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Work type | Standard term | Route | Records | Default tier |
| --- | --- | --- | --- | --- |
| `epic` | Initiative or epic; a new baseline area | `intake` (classify as an epic) → `define` (PRD) → `plan` (rough milestones) → for each milestone: `analyze` (SRS) → `design` (SDD, ADRs, API spec) → `plan` (readiness and tickets); returns to `intake` with each ticket; the `deliver` workflow runs a milestone's ready tickets, each as `intake` (light: ready check) → `analyze` (light: checked in intake: the cited SRS IDs still hold) → `design` (light: checked in intake: the cited design sections hold, or a decision request) → `implement` (in its own worktree) → `test` (with the ticket's check) | Work record: issue (the epic's own issue, linking the PRD and the project plan); each ticket: issue (each ticket's own issue). Creates: issue (the epic), ADR, ECR (feature-level, when changing an existing product), issue (the tickets). Creates or updates: PRD (a feature PRD or section on an existing product), SRS, SDD, API specification, security and privacy design, UX/UI design spec, project plan, test plan. | per ticket |
| `feature` | Perfective or adaptive change (ISO/IEC 14764) | `intake` (light) → `analyze` → `design` → `implement` → `test` → `review` → `release` | Work record: ECR. Creates: ECR, ADR (for a real decision), pull request, release note. Updates: SRS (in place), SDD (in place), API specification (in place), UX/UI design spec (in place). | R1 |
| `improvement` | Perfective or preventive change (ISO/IEC 14764) | `intake` (light) → `analyze` (light: checked in intake: the quality goal) → `design` → `implement` → `test` → `review` → `release` | Work record: ECR. Creates: ECR (with the quality goal and evidence), ADR (for a real decision), pull request. Updates: SDD (in place), security and privacy design (for a security improvement). | R1 |
| `bug` | Corrective change (ISO/IEC 14764), from a problem report | `intake` (light) → `analyze` (light: checked in intake: name the violated requirement) → `design` (light: checked in intake: design impact, often none) → `fix` → `test` → `review` → `release` | Work record: issue. Creates: issue (the problem report, with the root cause), work product (the regression test), ECR (only when the repair edits a standing document), pull request. | R1 |
| `chore` | Chore (Pivotal Tracker; Conventional Commits chore, build and ci); a standard change (ITIL) when the project pre-approves it | `intake` (light: confirm nothing users or callers see changes) → `implement` → `test` → `review` → `release` | Work record: issue. Creates: issue (the work item), pull request. | R0 |
| `spike` | Spike (XP); exploration or architecture enabler (SAFe) | `intake` (light: set the question and time box) → `analyze` (question, options and the evidence from primary sources) → `design` (always an ADR, proposed or accepted, plus a design section or prototype when the answer needs one); returns to `intake` with the research report, the ADR and the new work items it implies, without being asked; nothing ships | Work record: issue. Creates: issue (the spike, then the new work items it implies, always), ADR (always), research report (always: the question, sources and findings). Updates: SDD (a design section, when the answer changes the design). | R0 |
| `hotfix` | Hotfix (Git flow); an emergency change (ITIL) | `fix` (the smallest safe repair) → `test` (smoke tests) → `review` (expedited: the repair, its blast radius and rollback) → `release` (hotfix release) → `run-postmortem`; returns to `intake` with the backfilled ECR and follow-ups | Work record: issue (opened by `fix`, where a hotfix starts). Creates: issue (the hotfix), pull request (the repair, linked from the issue), release note, postmortem, ECR (backfilled). | R2 |
| `incident` | Incident (ITIL): restore the service; not a change | `run-incident-response` (restore the service) → `run-postmortem`; returns to `intake` with follow-up work items | Work record: incident record. Creates: incident record, postmortem, issue (the follow-ups). | not a change |

<!-- END GENERATED: work-type-routes -->

Each Records cell starts with the [work record](work-record.md): the record that holds the work's route line and state.

The default tier is where intake starts. It raises the tier when the request touches data, money, security or an irreversible change, as the [risk-tier port](ports/README.md#risk-assessment) defines.

### Depth per phase

● runs the phase fully, ○ checks it and records the result, often "no impact", and – skips it.

<!-- BEGIN GENERATED: work-type-depth -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Work type | Planning | Requirements | Design | Implementation | Testing | Deployment | Maintenance |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `epic` | ● | ● | ● | – | – | – | – |
| `feature` | ○ | ● | ● | ● | ● | ● | – |
| `improvement` | ○ | ○ | ● | ● | ● | ● | – |
| `bug` | ○ | ○ | ○ | ● | ● | ● | – |
| `chore` | ○ | – | – | ● | ● | ● | – |
| `spike` | ○ | ● | ● | – | – | – | – |
| `hotfix` | – | – | – | ● | ● | ● | ● |
| `incident` | – | – | – | – | – | – | ● |

<!-- END GENERATED: work-type-depth -->

### Returns

Some routes end by sending work back to intake instead of shipping:

- **Epic.** Each milestone loops through `analyze` and `design` back to `plan`, which cuts its tickets once the design is accepted (rolling-wave planning). Each ticket keeps its work type, such as feature or bug, but the milestone's analysis and design already cover it. So the [`deliver`](../../deliver/SKILL.md) workflow runs each ticket's `analyze` and `design` as light checks: the SRS IDs and design sections the ticket cites still hold. A real gap returns a decision request rather than being designed inside the ticket.
- **Spike.** A spike always ends with three records, without being asked: a research report with the question, the sources and the findings; an ADR, proposed or accepted, that records the answer; and the work items it implies, each with a work type. All three go back to `intake`. A design section or prototype is added when the answer needs one. A recommendation in the conversation alone does not end a spike.
- **Hotfix.** Ship first, then `run-postmortem`; intake records the change afterwards and backfills its ECR.
- **Incident.** `run-incident-response` restores the service and `run-postmortem` learns from it; their follow-ups enter `intake` as bugs, improvements or hotfixes.

## The greenfield path: an epic that builds a baseline

Use this path when a new product starts from an idea, with no code and few documents: an epic in build mode. It names which activity writes which standing document and when. It is a path through the ordinary activities, not an activity of its own: each step stops at its activity's stopping point, and the person or host decides what follows. For an existing product, resume at the affected decisions and update only the standing documents the change touches.

### Principles

- **Standing documents start proposed.** Each is created `proposed` when its first content is known and becomes `accepted` when its owner accepts it. The [catalog](../../artifacts/references/catalog.md#the-standing-set) lists the set and each [type reference](../../artifacts/references/types/README.md) holds its readiness checks.
- **Just in time, per milestone.** Write the sections the next milestone depends on, not the whole set up front. A section no milestone needs yet stays a heading with "not yet needed" and the milestone that will need it.
- **ECRs start with the first buildable slice.** Before that, decisions live in the standing documents and ADRs. Each change after that has an ECR that points at SRS IDs and design sections and updates the standing documents it affects.
- **No topic documents.** A topic that comes up, such as a permission model, an ontology or an integration, goes into the standard document the [routing table](../../artifacts/references/catalog.md#topic-to-document-routing) names.
- **Scale the depth.** A personal tool needs a short purpose and constraints note, not a business plan. Use [proportion](proportion.md).

### The path

| Step | Activity | Writes or updates | Useful result before moving on |
| --- | --- | --- | --- |
| 1. Purpose and direction | `define`, with `product-direction` and business strategy expertise when commercial direction is open | [PRD](../../artifacts/references/types/prd.md), proposed | Intended user, problem, current workaround, outcome, scope and non-goals, success signal, first slice and milestone order. Evidence is separated from demand or revenue hypotheses. |
| 2. Requirements | `analyze`, with `requirements-engineering` | [SRS](../../artifacts/references/types/srs.md), proposed: the requirements the first milestone needs, with stable IDs and quality targets | Testable requirements and acceptance for the first useful experience; open decisions with owners. |
| 3. Design | `design`, with `software-architecture`, `software-security` and interface expertise | [SDD](../../artifacts/references/types/sdd.md) (context, constraints, building blocks, the sections the software types require), [ADRs](../../artifacts/references/types/adr.md), [UX/UI design spec](../../artifacts/references/types/design-spec.md) for the first screens, [API specification](../../artifacts/references/types/api-spec.md) for the first interfaces, [security and privacy design](../../artifacts/references/types/security-and-privacy.md) when the product holds personal or sensitive data | Options compared, consequential claims (licensing, pricing, platform, protocol) verified, decisions recorded as ADRs and accepted or blocked. |
| 4. Plan the milestones | `plan` | [Project plan](../../artifacts/references/types/project-plan.md): rough milestones from the PRD, then the first milestone with entry and exit criteria, its slices and tickets once its design is accepted; later milestones stay outlines | Each ticket points at SRS IDs, SDD sections and screens. |
| 5. Test approach | `test` | [Test plan](../../artifacts/references/types/test-plan.md): levels, CI gates and the first milestone's exit gates; evaluation sets for AI components | The milestone's exit criteria can be checked. |
| 6. Foundations | `setup` | [README and CONTRIBUTING](../../artifacts/references/types/repository-readme.md), proposed, with planned commands marked; the artifact home map | A contributor knows where each document lives and how the repository will be built. This step can come first, because it chooses no stack and creates no application file. |
| 7. Readiness for the first milestone | `plan` | Readiness answer in the project plan | Ready, ready with limits or not ready, with what is missing, the loose ends and a recommendation. |
| 8. First buildable slice | `implement`, then `test` | The application skeleton on the accepted stack, as the first ticket, with its commands replacing the planned ones; the first [ECR](../../artifacts/references/types/ecr.md), work products, verification evidence; accepted documents updated with what was built | A verified slice. Implemented-state SDD views are reconciled with what was actually built. |

Steps 1 to 6 often overlap. Requirements and design can run as parallel threads; keep them straight with [engagement state](work-record.md#when-the-work-needs-an-engagement-state). The order shows dependencies, not required meetings, invocations or files. A file named after a phase does not prove the phase happened.

### Ready for the first milestone

The milestone's entry criteria come from the project plan. For a greenfield product they usually are:

- the PRD and the SRS sections the milestone needs are accepted;
- the SDD sections the milestone's slices touch are accepted, and the decisions behind them are accepted ADRs, not proposed ones;
- the API specification covers each interface the milestone exposes, with semantics, errors and auth, not only a list of endpoints;
- the test plan names the milestone's exit gates;
- accounts, access and environments the slices need are ready.

Everything else can stay proposed. Report what is missing rather than writing documents no milestone needs yet.

### Carry consequential decisions across phases

Use the [consequential finding policy](authority.md#consequential-findings) whenever an issue changes the product or operating constraints. Specialists investigate facts and options; the policy decides whether a user decision is needed. Keep proposed and accepted choices distinct, and carry answers into the dependent requirements, design, tests and plan.

If the user rejects a critical dependency's terms or capabilities, keep the product requirement and reopen the affected design. Compare replacements against the required behavior, portability, accessibility and maintenance needs. Do not silently change the product or treat a prototype as production-ready. A bounded technical spike is evaluation evidence, labelled as disposable, not an accepted production commitment.

## Signals that start maintenance work

Maintenance work does not start on its own. A signal from operation, users, suppliers or the business triggers it, and the activity that processes the signal turns it into a work item at intake.

<!-- BEGIN GENERATED: work-type-signals -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Signal | Examples | Processed by | Becomes | Basis |
| --- | --- | --- | --- | --- |
| Operational events | alerts, SLO burn, error spikes, outages | `run-incident-response` | Incident; then a hotfix, bug or improvement | ITIL event and incident management |
| User-reported problems | support tickets, bug reports | `intake` | Bug, or an incident when the service is down | ITIL incident management; ISO/IEC 14764 problem report |
| Recurring causes | repeat incidents, postmortem findings, operations review trends | `run-postmortem`, `run-operations-review` | Bug or improvement | ITIL problem management |
| Security and dependency advisories | CVE alerts, scanner findings, end-of-life notices | `run-security-maintenance`, `run-dependency-maintenance` | Chore; a hotfix when exploited | ISO/IEC 14764 adaptive and preventive change; ISO/IEC 27001 vulnerability management |
| Product signals | analytics, experiments, engagement, customer feedback and interviews | `run-product-feedback-analysis` | Improvement, feature or epic; or input to strategy | ISO/IEC 14764 perfective change; ITIL continual improvement |
| External obligations | regulation, audits, contracts, platform changes | `run-compliance-assessment` | Feature, improvement or chore | ISO/IEC 14764 adaptive change |
| Internal quality | technical debt, slow or fragile areas, performance and resilience reviews | `run-quality-review` | Improvement; a bug when behavior violates a requirement | ISO/IEC 14764 perfective and preventive change; ISO/IEC 25010 quality characteristics |
| Internal security weaknesses | security concerns about existing code, review and scanner findings in the code | `run-security-review` | Improvement; a hotfix when exploited | ISO/IEC 14764 preventive change; ISO/IEC 27001 technical vulnerability management |
| Business direction | strategy, roadmap bets, new products | Business strategy work; accepted bets arrive at intake | Epic | ISO/IEC/IEEE 15288 business or mission analysis |

<!-- END GENERATED: work-type-signals -->

## Basis

The model follows established standards without copying them: ISO/IEC/IEEE 15288 and 12207 (processes applied recursively at each level, and tailored to the work), ISO/IEC/IEEE 29148 (stakeholder requirements in the PRD, software requirements in the SRS), ISO/IEC 14764 and IEEE 828 (corrective, adaptive, perfective and preventive change under change control, with impact analysis), ITIL (event, incident and problem management; standard, normal and emergency change; continual improvement), XP and SAFe (spikes and enablers), PMBOK rolling-wave planning, and ISO/IEC 27001 vulnerability management.
