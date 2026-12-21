# Handoff: what the next phase needs

This reference says what crosses a phase boundary: what the next activity needs to start safely, and where it comes from. Read it when one phase hands work to another, or when you check what you received before depending on it.

The lifecycle is a graph of outcomes, not a compulsory pipeline. A request can start at any activity and stop at its result. When several activities are carried forward, each hands off accepted decisions, artifacts and evidence to the next, and the next activity checks what it received before depending on it.

A **handoff** is the set of accepted outcomes, decisions, evidence and open questions the next phase needs to start safely. It is not a document type and not an approval gate. One phase may satisfy a handoff with several artifacts: an ECR section, a design proposal, a design specification, a C4 view, a contract, a test result or a runbook.

The contract for each artifact says what that artifact must contain. This reference says what the **consumer** needs at the boundary. If an artifact is missing content the next phase depends on, the handoff is incomplete even when every document exists.

## The rule

> Hand off content, not documents. Link the authoritative source; do not copy it into a new handoff file.

A handoff can be assembled from linked artifacts. At each handoff, the next activity should be able to identify:

- the accepted outcome and scope;
- the current artifact and its authority;
- the revision, target or environment actually checked;
- the evidence and its limits;
- the decisions still open and their owners;
- what may start, what must wait and what is blocked;
- the next activity and its stopping point.

Use the [`artifacts`](../../artifacts/SKILL.md) skill for the artifact contract and [artifact assurance](../../artifacts/references/assurance.md) for consistency and convergence. When implementation needs a dependency-ordered breakdown, use [implementation preparation](implementation-preparation.md).

## Delegation envelope

A delegate inside the same engagement receives a **delegation envelope**, not a phase handoff. The envelope is a [work order](ports/README.md#work-order), and the schema owns its fields; [delegation](delegation.md#the-envelope) owns when to send one. Nothing about a next phase travels, because the delegate stays inside its own phase; the bullets above are the content when ownership moves to a different phase.

Two fields are easy to drop and expensive to lose:

- **Thread.** The work item and the phase it is in, so the delegate knows which decision space it is working inside. A phase alone is not a thread.
- **Revision.** The commit, file hash or target actually checked. "The latest artifact" is not a revision, and a claim without one cannot be verified later.

The envelope is not a new artifact type. Record it in the change record or the pull-request description and link it; do not create a handoff document to carry it.

## Phase handoff matrix

Each row is a boundary the work can cross: what the next phase needs before it starts, and the artifacts that usually carry it.

| From | To | What the next phase needs | Carried by |
| --- | --- | --- | --- |
| Intake | Requirements / Implementation | Outcome `ready`, work type, mode, route, shaped ticket, risk tier, sources cited, open questions | Issue or tracker ticket, PRD, SRS IDs |
| Intake | Product definition | A request too large for one ticket, classified as an epic, with its source and the decision it needs | Issue or tracker ticket, roadmap bet, strategy brief |
| Setup | Project planning | Working context, commands, artifact home map and accepted constraints are discoverable | README, CONTRIBUTING, artifact home map, ECR workspace pointer |
| Product definition | Project planning | Accepted PRD: outcome, audience, scope and non-goals, first slice, milestone order, open decisions and owners | PRD, research report, product feedback analysis |
| Project planning | Requirements | A rough milestone plan names the milestone in focus, its outcome and entry criteria, and the PRD sections it rests on | Project plan, PRD |
| Project planning | Implementation | Milestone readiness answer, ticket in the work-order shape with SRS IDs, design sections, screens, acceptance, dependencies and risk tier | Project plan, issue or tracker ticket |
| Requirements | Design | Actors and permissions, behavior, quality constraints and observable acceptance are sufficient; open decisions are named | SRS or ECR requirements and acceptance, or a decision blocker; PRD, issue, research report, product feedback analysis |
| Requirements | Design | In parallel: a material design question can be explored while requirements settle; the open requirement is named | Parallel threads, provisional design options, open decision |
| Requirements analysis | Implementation | Requirement IDs ready for implementation, acceptance, the settled design choices they depend on, test seam | SRS or ECR requirements, issue |
| Design | Design validation | The chosen direction still carries material uncertainty about behavior, feasibility or quality | Validation evidence, revised option or explicit limit |
| Design validation | Design | Evidence supports, limits or contradicts the direction | Updated proposal, accepted or reopened decision |
| Design | Project planning | The milestone's accepted SDD sections, ADRs, screens and interfaces, and the accepted validation evidence for each component type; readiness and tickets are next | SDD, ADRs, design spec, API specification, prototype, contract probe, evaluation set, usage examples, project plan |
| Design | Implementation preparation | Decision or proposed target, affected components and software types, alternatives, linked design artifacts, seam, validation, consequential decisions understood or blocked, what may start and what is blocked | Design proposal or ECR solution design, design specification, data model, C4/sequence/state views, RFC/ADR when independent |
| Implementation preparation | Implementation | Dependency-ordered increments, verification per slice, migration and rollback | ECR implementation strategy, issue |
| Implementation | Testing | Actual revision, changed behavior, protected behavior, planned checks, deviations | Work products, code and tests, ECR implementation and verification, PR |
| Implementation | Review | Diff range at a head revision, spec or its absence, standards, risk tier, checks already run | PR, ECR implementation section, issue |
| Review / testing | Implementation | Review or [test](../../test/SKILL.md) findings at the checked revision, each in the [four-part shape](review-findings.md#the-four-parts), returned inside the implement, test and review loop to be fixed and rechecked | Review findings, test evidence, PR |
| Implementation | Design | Reopen: implementation reveals a missing state, an invalid contract or a contradicted premise | Reopened design thread, updated seam, dependent work paused |
| Testing | Design | Reopen: observed behavior contradicts the accepted design or an assumption | Updated design proposal, ECR, recheck of dependents |
| Testing | Deployment | Checked behavior at the current head, evidence, findings, coverage gaps, risk, readiness | ECR verification and change review, PR, test evidence, release readiness |
| Deployment | Maintenance | Actual artifact, target, gates, rollout, recovery, signals, runbook and SLO updates and observed state, kept separate | Release note, deployment record, runbook, signal contract |
| Maintenance | Incident / learning | A signal, user impact or review finding warrants action: impact, response, recovery evidence, open questions | Incident record, operations review, runbook, change proposal |
| Incident | Postmortem | Impact is stabilized and evidence is preserved: timeline, impact, response, recovery | Incident record, recovery evidence, logs and signals, runbook, postmortem draft |
| Postmortem | Intake | Causal analysis; learning actions that change a requirement, design, control or runbook, as follow-up work items with owners; changed assumptions; the backfilled ECR of a hotfix | Postmortem, action register, follow-up work items, ECR or decision |
| Maintenance / postmortem | Design | Reopen: a signal, incident or review changes an assumption or reveals a gap | Incident record or postmortem, ECR update, new decision |
| Design | Intake | For a spike: the question answered in an ADR, proposed or accepted, resting on a research report with its sources, and the new work items it implies, always and without being asked; nothing ships | Research report, ADR, work items; SDD section when the design changes |
| Any reopen | Earlier phase | What changed, the invalidated premise, dependent work, pause and authority | Design proposal, ECR or decision, verification evidence |

Signals from operation start maintenance work, and the activity that processes each signal raises a work item at `intake`; [work types](work-types.md#signals-that-start-maintenance-work) maps each signal to the work types it raises. Maintenance activities notice problems and raise work; delivery activities carry it out. `run-quality-review` and `run-security-review` stop at work items, and `fix` and `implement` make the change on the route `intake` returns. `run-dependency-maintenance` also starts during delivery when an update is due. None of them requires a full lifecycle.

`review` closes implementation: it follows testing and is the gate before merge. Security, privacy and governance are **methods** that attach to the activity that owns the decision and evidence; they do not form a separate phase.

## What each handoff must make visible

### Requirements to design

The designer must know who acts, what they may do, what observable result is promised, which quality constraints matter and which decisions are still open. A list of features is not enough.

### Design to implementation

The implementer must know the accepted decision, the affected components and types, the alternatives that were rejected, the linked design artifacts that define the behavior, the seam between components, what evidence validated the direction and what may start or must wait.

A design specification is the usual carrier for the interface handoff: flows, screens, states, content, components, tokens, responsive behavior, accessibility, motion and assets. C4, sequence and state views carry the system handoff. A design proposal carries the decision and the rejected alternatives.

### Implementation to testing

The verifier must know the actual revision, the behavior that changed, the behavior that must not change, the checks already planned or run and any deviations from the accepted design. A summary of intentions is not evidence.

### Testing to deployment

Whoever performs the deployment must know what was actually checked, at which revision and target, what failed or was skipped, what risk remains and whether readiness is ready, limited or blocked.

### Deployment to maintenance

The operator must know the target, rollout state, recovery path, signals, runbook changes and what was observed after release. A merge or build is not a deployment.

### Maintenance to learning

The reviewer must know impact, response, recovery evidence and what remains unknown. Do not collapse customer impact into response duration.

## Recording the handoff

- Put the summary in the owning artifact (ECR, design proposal, release note, incident record) and link the source.
- State the revision or target for every claim that depends on one.
- Separate confirmed evidence, plan and unknown.
- Name what may start and what is blocked.
- Keep one authority per concern; do not create a second copy because a handoff is convenient.
- When a handoff changes, reopen the dependent decision rather than silently updating a summary.

## Proportionality

A small fix may hand off in one paragraph with a revision and a test result. A boundary-changing design needs a decision, linked artifacts, a seam and validation evidence. The test is whether the next reader can act, not whether a handoff template was filled.
