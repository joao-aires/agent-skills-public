# Activity catalog: choose the work and its stopping point

This catalog lists the activities of the **sdlc bundle**, with when to use each one and the result it ends on. Read it to choose the activity whose stopping point matches a request, or to answer "what should I do next?". Each activity's skill opens with an At a glance block that gives its first step, what it produces, where it stops and what follows; the skill owns its method.

The complete list of skills across every plugin, generated from metadata, is in the repository [reference](https://github.com/joao-aires/agent-skills-public/blob/main/docs/reference.md#skills).

## How to use the catalog

- Choose the activity whose stopping point matches the request. Supporting methods deepen the work but do not change the stopping point, and they do not silently start another activity.
- A request that names no activity enters through `intake`, which returns its [route](work-types.md#routes).
- If the request spans several activities, move through them in turn: each stops at its own result and [asks before moving on](transitions.md#ask-before-moving-on) to the next. A new product follows the [greenfield foundation path](work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline).
- Several activities may run as parallel threads, especially requirements and design or frontend and backend design. Keep them in the [engagement state](work-record.md#when-the-work-needs-an-engagement-state); report the current focus and do not pretend an inactive thread is finished.
- If the request is for help, explain the matching activity and its result; do not start it.
- Artifact writing guidance is not an activity. Each artifact type has one reference in [artifacts](../../artifacts/SKILL.md), listed in the [artifact catalog](../../artifacts/references/catalog.md), with its contract, writing guide, readiness checks and example. The activity that writes a document reads its reference; the reference names that activity. Resolve homes with [artifact homes](../../artifacts/references/homes.md).

## Core activities

| Activity | Use when | Ends on |
| --- | --- | --- |
| [intake](../../intake/SKILL.md) | Any request arrives, from a bug report to a new product idea, or someone asks whether a ticket is ready | Work type, mode, risk tier and route, and one outcome: ready, needs-clarification, escalate-to-product, deferred or rejected with a reason code; no analysis or code |
| [setup](../../setup/SKILL.md) | New project foundations or existing-project adoption | Working context, commands, foundations and artifact home map, before feature implementation |
| [define](../../define/SKILL.md) | A new product or a large initiative: whether to pursue it, for whom, its outcome, scope, first slice, feasibility and milestone order are open | An accepted PRD, or a proposed one with named open decisions; no milestone plan, requirements, design or code |
| [plan](../../plan/SKILL.md) | An accepted PRD needs milestones; "are we ready for this milestone?"; a milestone needs tickets | The requested planning result: rough milestones, a readiness answer, or slices and tickets in the work-order shape; no product decision, requirements, design or code |
| [analyze](../../analyze/SKILL.md) | A request, ticket or conversation needs testable requirements; elicit mode for uncertain needs, synthesize mode for what was already agreed | Testable requirements and observable acceptance ready for design or implementation, or decision blockers |
| [design](../../design/SKILL.md) | Consequential UX, contract, AI or architecture choices need options and a decision | A design accepted, limited or blocked before code; no implementation |
| [implement](../../implement/SKILL.md) | A ticket or defined change is ready to build | A pushed change, green checks at that revision and every review comment settled |
| [fix](../../fix/SKILL.md) | A defect needs repair, on the bug or hotfix route | Repaired behavior and its evidence; no unrelated cleanup |
| [test](../../test/SKILL.md) | Evidence for a change or journey is needed; verification and completion evidence | Claimed behavior verified with checks, observations and gaps, or a precise blocker |
| [review](../../review/SKILL.md) | A branch, pull request or diff needs review, or implementation reaches its review step | Standards and spec findings in the [four-part shape](review-findings.md#the-four-parts), with what was not checked; no source edits, posting or merge |
| [release](../../release/SKILL.md) | Readiness or a named authorized delivery action | A prepared assessment or verified execution at the named release or deployment boundary |
| [run-production-readiness-review](../../run-production-readiness-review/SKILL.md) | A service, launch or material change needs a scoped readiness verdict | Ready, ready with limits, or not yet ready, backed by evidence |
| [run-product-feedback-analysis](../../run-product-feedback-analysis/SKILL.md) | Shipped product behavior or user evidence needs interpretation | Findings, limits, open questions and their decision implications |
| [run-dependency-maintenance](../../run-dependency-maintenance/SKILL.md) | Dependency or runtime updates and update PRs need review | Each update accepted with compatibility evidence, or a precise blocker |

[review](../../review/SKILL.md) is the activity for a code change: it reviews the standards and spec axes from an independent context, sets its depth by the risk tier and stops at findings. Review is not testing, and it does not check documents; [review findings](review-findings.md#how-it-composes-with-the-review-axes) names the owner of each other concern.

## Operate and learn

| Activity | Use when | Ends on |
| --- | --- | --- |
| [run-incident-response](../../run-incident-response/SKILL.md) | Live service impact, degradation or suspected incident | A stabilized service with evidence and handover, or a precise blocker |
| [run-security-maintenance](../../run-security-maintenance/SKILL.md) | Credential lifecycle or vulnerability remediation | Every affected consumer or target verified or dispositioned |
| [run-operations-review](../../run-operations-review/SKILL.md) | Recurring operational review | A closed review with prioritized findings, bounded actions and owners |
| [run-postmortem](../../run-postmortem/SKILL.md) | Incident learning and action follow-up | A reviewed postmortem with actions verified or explicitly dispositioned |
| [run-quality-review](../../run-quality-review/SKILL.md) | What to improve next: technical debt, slow, fragile or inconsistent areas, a performance or resilience review | Prioritized work items for `intake`, each with a quality goal, suggested work type and risk tier; no code changes |
| [run-security-review](../../run-security-review/SKILL.md) | Whether code, configuration or data flows are secure; a security concern about existing code | Prioritized work items for `intake`, each with the weakness, threat, suggested work type and risk tier, and residual risks; no code changes |
| [run-compliance-assessment](../../run-compliance-assessment/SKILL.md) | GDPR, CCPA/CPRA, SOC 2, a DPIA or another scoped compliance question | An assurance assessment with applicability, controls mapped to evidence, gaps and a disposition; no certification, legal advice or external submission |

## Assure

Security design is a **method**, not a phase: it attaches to the activity that owns the decision and evidence. A compliance assessment is an activity of its own, listed with the operating activities above.

| Method | Use when | Output |
| --- | --- | --- |
| [software-security](../../software-security/SKILL.md) | Trust boundaries, data flow, privacy, authority placement, authentication, authorization, sessions, federation or machine identity | Security and privacy decisions in an ADR or ECR, verification evidence and residual risk |

## Deliver ready tickets

[deliver](../../deliver/SKILL.md) is the workflow that builds a set of ready tickets, usually a milestone `plan` has broken down. It writes no code itself: each ticket runs its own route in a separate context.

| Workflow | Use when | Ends on |
| --- | --- | --- |
| [deliver](../../deliver/SKILL.md) | Tickets are ready and someone wants them built: "build milestone M1", "work through the ready tickets" | Each ticket merged into the integration branch or blocked on a recorded decision, with status in the tracker; one integrated review over the milestone's diff, then a question before `release` |

## Find the position

[whereami](../../whereami/SKILL.md) is the workflow that places a whole project, usually one that reached the process halfway.

| Workflow | Use when | Ends on |
| --- | --- | --- |
| [whereami](../../whereami/SKILL.md) | "Where are we?", "what's left?", or design documents, a plan and decisions already exist | A report of the position and what is off course; after the user's answer, the saved position and a work item for each separate correction, ready for `intake`; no document or code changes |

## Design modes

Design is one activity with several modes. They are not separate activities or phases.

| Mode | Use when | Output |
| --- | --- | --- |
| Frame | The decision, constraints, components or types are unclear | Bounded question, affected types, current state or greenfield |
| Explore options | A consequential choice has more than one plausible direction | Three or more materially different options with lenses |
| Represent | The options cannot be judged from text alone | Type-appropriate wireframes, mockups, contracts, sequences, state machines or evaluation plans |
| Decide | A direction is supportable or must be blocked, or a conversation already settled a technical design | Design proposal, recommendation, owner, status and revisit trigger |
| Validate | Material uncertainty remains about behavior, feasibility or quality | Validated, limited or blocked evidence |
| Review / hand off | Implementation or another reviewer will depend on the design | Findings, accepted design, seam, open decisions and authority |

Use the modes proportionately. A small local change may need only a short decision and review. When design threads run in parallel with requirements or implementation, keep them in the [engagement state](work-record.md#when-the-work-needs-an-engagement-state).

## Explicit workflows

These are named workflows, not default activities. They require an explicit request or a deliberate selection by the user. Upstream names, bodies and native controls are preserved where applicable.

| Workflow | Origin | Use when | Output |
| --- | --- | --- | --- |
| [grill-me](../../grill-me/SKILL.md) | Upstream | The user wants a plan or design stress-tested by interview | Sharpened plan or design |
| [grilling](../../grilling/SKILL.md) | Upstream | The interview technique `grill-me` calls | Questions that expose assumptions |
| [retro](../../retro/SKILL.md) | Local | A coding session needs retrospective learning | Retrospective findings |
