# Work types: what kind of work was asked for, and its route

Three concepts describe any piece of work:

- An **activity** says what is done, such as `analyze`, `implement` or `run-postmortem`.
- An **artifact** says what is written and where. Standing documents (PRD, SRS, SDD, API specification, ADRs, security and privacy design, test plan, project plan) are the baseline and the system of record, each in the one home `setup` records. Change records, chiefly the ECR, say what changed and why.
- A **work type** says what kind of work was asked for. It selects the **route**: which activities run, at what depth, and which artifacts they create or update.

Two modifiers set the depth inside a route: the **mode** (build a baseline or change one) and the **risk tier** (R0 to R3).

```text
request → intake: work type, mode, risk tier → route → activities → create or update artifacts
        → release → operation produces signals → new requests
```

Read this reference when `intake` classifies a request, when an activity needs the depth its route sets, or when a signal from operation has to become work. The tables are generated from [`work-types.json`](work-types.json) by `python scripts/work_types.py --write`; change the data, not the tables.

## Choose the work type

`intake` classifies every request, from a one-line bug to a new application, and states the route in one line before any work starts. Choose by what was asked, not by how large it feels:

| Work type | Choose it when |
| --- | --- |
| `epic` | The request is too large for one ticket: a new product, a new area or an initiative that needs milestones |
| `feature` | New or changed behavior that fits one ticket |
| `improvement` | Existing behavior gets better: performance, reliability, security, maintainability or usability, with no new promise to users |
| `bug` | Behavior differs from an accepted requirement or the intended behavior it rests on. A report that asks for behavior nobody specified is a feature. |
| `standard-change` | A routine, low-risk change of a kind the project has pre-approved, such as a patch-level dependency update or a scheduled rotation. Without a pre-approved list, patch and minor updates with no breaking change are standard changes; a major version is an improvement |
| `spike` | A question must be answered before the work can be decided or sized, such as "should we use X or Y? don't build it yet"; the answer is a document, and nothing ships |
| `emergency-fix` | A live problem needs a change now; intake records it after the fact and backfills the ECR |
| `incident` | The service is down or degraded; restore it first. An incident is not a change. |

An open question about quality or security, such as "what should we improve next?" or "is this secure?", is not yet an improvement: `run-quality-review` or `run-security-review` answers it with work items, which come back to intake. A request that already names the change and its goal, such as "harden this endpoint against account enumeration", is an improvement now.

When a light check finds real impact, such as a bug that turns out to need a new requirement, intake reclassifies the request and returns the new route. Tickets that `plan` cut from an epic arrive citing requirement IDs and design sections, and pass quickly.

## Mode: build or change a baseline

The mode follows one question: do accepted documents already cover this area?

- **Build.** No accepted document covers it. Elicit and specify, and write or extend the standing documents: the PRD, the SRS, the SDD with its C4 views, the API specification, ADRs, the security and privacy design. They start `proposed` and are accepted milestone by milestone.
- **Change.** Accepted documents cover it. Run an impact analysis: find which requirement IDs and which design views or interfaces are added or changed, edit those documents in place in the same pull request as the code, and list each edit in the ECR, for example "SDD §5.2: added NotificationService between Booking and Email". An ECR is required whenever change mode edits a standing document; by default it lives in `docs/changes/`. Create a new document only for something genuinely new: an ADR for a real decision, a UI prototype, an API specification for a new service. There is no separate architecture diff: the Git diff is exact, and the ECR is its readable summary.
- **Light check.** The route asks only for confirmation. A light check is not a separate step: the step before it on the route makes the check at its own stop, without loading the light step's activity, and records "no requirement impact" or "no design impact" in the work record, so a reviewer can see it was checked. For a bug, `intake` names the requirement the behavior violates and checks the design impact; inside `deliver`, a ticket's `intake` confirms that the requirement IDs and design sections it cites still hold. The route keeps the light step, drawn as a hollow stop, so the phase it checks stays visible. The first step of a route always loads its activity.

The route sets the depth for each phase; the mode decides whether that depth writes new documents or edits existing ones.

## Routes

<!-- BEGIN GENERATED: work-type-routes -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Work type | Standard term | Route | Records | Default tier |
| --- | --- | --- | --- | --- |
| `epic` | Initiative or epic; a new baseline area | `intake` (classify as an epic) → `define` (PRD) → `plan` (rough milestones) → for each milestone: `analyze` (SRS) → `design` (SDD, ADRs, API spec) → `plan` (readiness and tickets); returns to `intake` with each ticket; the `deliver` workflow runs a milestone's ready tickets, each as `intake` (light: ready check) → `analyze` (light: checked in intake: the cited SRS IDs still hold) → `design` (light: checked in intake: the cited design sections hold, or a decision request) → `implement` (in its own worktree) → `test` (with the ticket's check) | Work record: project plan (the PRD carries the route line until `plan` writes the project plan); each ticket: issue (each ticket's own issue). Creates: ADR, ECR (feature-level, when changing an existing product), issue (the tickets). Creates or updates: PRD (a feature PRD or section on an existing product), SRS, SDD, API specification, security and privacy design, UX/UI design spec, project plan, test plan. | per ticket |
| `feature` | Perfective or adaptive change (ISO/IEC 14764) | `intake` (light) → `analyze` → `design` → `implement` → `test` → `review` → `release` | Work record: ECR. Creates: ECR, ADR (for a real decision), pull request, release note. Updates: SRS (in place), SDD (in place), API specification (in place), UX/UI design spec (in place). | R1 |
| `improvement` | Perfective or preventive change (ISO/IEC 14764) | `intake` (light) → `analyze` (light: checked in intake: the quality goal) → `design` → `implement` → `test` → `review` → `release` | Work record: ECR. Creates: ECR (with the quality goal and evidence), ADR (for a real decision), pull request. Updates: SDD (in place), security and privacy design (for a security improvement). | R1 |
| `bug` | Corrective change (ISO/IEC 14764), from a problem report | `intake` (light) → `analyze` (light: checked in intake: name the violated requirement) → `design` (light: checked in intake: design impact, often none) → `fix` → `test` → `review` → `release` | Work record: issue. Creates: issue (the problem report, with the root cause), work product (the regression test), ECR (only when the repair edits a standing document), pull request. | R1 |
| `standard-change` | Standard change (ITIL): routine, low risk, pre-approved | `intake` (light: confirm it is routine) → `implement` → `test` → `review` → `release` | Work record: issue. Creates: issue (the work item), pull request. | R0 |
| `spike` | Spike (XP); exploration or architecture enabler (SAFe) | `intake` (light: set the question and time box) → `analyze` (question, options and the evidence from primary sources) → `design` (always an ADR, proposed or accepted, plus a design section or prototype when the answer needs one); returns to `intake` with the research report, the ADR and the new work items it implies, without being asked; nothing ships | Work record: research report. Creates: ADR (always), research report (always: the question, sources and findings), issue (the new work items, always). Updates: SDD (a design section, when the answer changes the design). | R0 |
| `emergency-fix` | Emergency change (ITIL) | `fix` (hotfix) → `test` (smoke tests) → `release` (hotfix release) → `run-postmortem`; returns to `intake` with the backfilled ECR and follow-ups | Work record: pull request (until the ECR is backfilled, which then takes over). Creates: pull request (the hotfix), release note, postmortem, ECR (backfilled). | R2 |
| `incident` | Incident (ITIL): restore the service; not a change | `run-incident-response` (restore the service) → `run-postmortem`; returns to `intake` with follow-up work items | Work record: incident record. Creates: incident record, postmortem, issue (the follow-ups). | not a change |

<!-- END GENERATED: work-type-routes -->

Each Records cell starts with the [work record](transitions.md#the-work-record): the record that holds the work's route line and state.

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
| `standard-change` | ○ | – | – | ● | ● | ● | – |
| `spike` | ○ | ● | ● | – | – | – | – |
| `emergency-fix` | – | – | – | ● | ● | ● | ● |
| `incident` | – | – | – | – | – | – | ● |

<!-- END GENERATED: work-type-depth -->

### Returns

Some routes end by sending work back to intake instead of shipping:

- **Epic.** Each milestone loops through `analyze` and `design` back to `plan`, which cuts its tickets once the design is accepted (rolling-wave planning). Each ticket keeps its work type, such as feature or bug, but the milestone's analysis and design already cover it. So the [`deliver`](../../deliver/SKILL.md) workflow runs each ticket's `analyze` and `design` as light checks: the SRS IDs and design sections the ticket cites still hold. A real gap returns a decision request rather than being designed inside the ticket.
- **Spike.** A spike always ends with three records, without being asked: a research report with the question, the sources and the findings; an ADR, proposed or accepted, that records the answer; and the work items it implies, each with a work type. All three go back to `intake`. A design section or prototype is added when the answer needs one. A recommendation in the conversation alone does not end a spike.
- **Emergency fix.** Ship first, then `run-postmortem`; intake records the change afterwards and backfills its ECR.
- **Incident.** `run-incident-response` restores the service and `run-postmortem` learns from it; their follow-ups enter `intake` as bugs, improvements or emergency fixes.

## Signals that start maintenance work

Maintenance work does not start on its own. A signal from operation, users, suppliers or the business triggers it, and the activity that processes the signal turns it into a work item at intake.

<!-- BEGIN GENERATED: work-type-signals -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Signal | Examples | Processed by | Becomes | Basis |
| --- | --- | --- | --- | --- |
| Operational events | alerts, SLO burn, error spikes, outages | `run-incident-response` | Incident; then an emergency fix, bug or improvement | ITIL event and incident management |
| User-reported problems | support tickets, bug reports | `intake` | Bug, or an incident when the service is down | ITIL incident management; ISO/IEC 14764 problem report |
| Recurring causes | repeat incidents, postmortem findings, operations review trends | `run-postmortem`, `run-operations-review` | Bug or improvement | ITIL problem management |
| Security and dependency advisories | CVE alerts, scanner findings, end-of-life notices | `run-security-maintenance`, `run-dependency-maintenance` | Standard change; an emergency fix when exploited | ISO/IEC 14764 adaptive and preventive change; ISO/IEC 27001 vulnerability management |
| Product signals | analytics, experiments, engagement, customer feedback and interviews | `run-product-feedback-analysis` | Improvement, feature or epic; or input to strategy | ISO/IEC 14764 perfective change; ITIL continual improvement |
| External obligations | regulation, audits, contracts, platform changes | `run-compliance-assessment` | Feature, improvement or standard change | ISO/IEC 14764 adaptive change |
| Internal quality | technical debt, slow or fragile areas, performance and resilience reviews | `run-quality-review` | Improvement; a bug when behavior violates a requirement | ISO/IEC 14764 perfective and preventive change; ISO/IEC 25010 quality characteristics |
| Internal security weaknesses | security concerns about existing code, review and scanner findings in the code | `run-security-review` | Improvement; an emergency fix when exploited | ISO/IEC 14764 preventive change; ISO/IEC 27001 technical vulnerability management |
| Business direction | strategy, roadmap bets, new products | Business strategy work; accepted bets arrive at intake | Epic | ISO/IEC/IEEE 15288 business or mission analysis |

<!-- END GENERATED: work-type-signals -->

## Basis

The model follows established standards without copying them: ISO/IEC/IEEE 15288 and 12207 (processes applied recursively at each level, and tailored to the work), ISO/IEC/IEEE 29148 (stakeholder requirements in the PRD, software requirements in the SRS), ISO/IEC 14764 and IEEE 828 (corrective, adaptive, perfective and preventive change under change control, with impact analysis), ITIL (event, incident and problem management; standard, normal and emergency change; continual improvement), XP and SAFe (spikes and enablers), PMBOK rolling-wave planning, and ISO/IEC 27001 vulnerability management.
