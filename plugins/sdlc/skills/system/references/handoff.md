# Handoff: what the next phase actually needs

A **handoff** is the set of accepted outcomes, decisions, evidence and open questions the next phase needs to start safely. It is not a document type and not an approval gate. One phase may satisfy a handoff with several artifacts: an ECR section, a design proposal, a design specification, a C4 view, a contract, a test result or a runbook.

The contract for each artifact says what that artifact must contain. This reference says what the **consumer** needs at the boundary. If an artifact is missing content the next phase depends on, the handoff is incomplete even when every document exists.

## The rule

> Hand off content, not documents. Link the authoritative source; do not copy it into a new handoff file.

A handoff can be assembled from linked artifacts. The reader should be able to see:

- the accepted outcome and scope;
- the current artifact and its authority;
- the revision, target or environment actually checked;
- the evidence and its limits;
- the decisions still open and their owners;
- what may start, what must wait and what is blocked.

## Delegation envelope

A delegate inside the same engagement receives a **delegation envelope**, not a phase handoff. The envelope is a [work order](ports/README.md#work-order), and the schema owns its fields; [delegation](delegation.md#the-envelope) owns when to send one. Nothing about a next phase travels, because the delegate stays inside its own phase; the bullets above are the content when ownership moves to a different phase.

Two fields are easy to drop and expensive to lose:

- **Thread.** The work item and the phase it is in, so the delegate knows which decision space it is working inside. A phase alone is not a thread.
- **Revision.** The commit, file hash or target actually checked. "The latest artifact" is not a revision, and a claim without one cannot be verified later.

The envelope is not a new artifact type. Record it in the change record or the pull-request description and link it; do not create a handoff document to carry it.

## Phase handoff matrix

| From | To | Handoff content | May be assembled from |
| --- | --- | --- | --- |
| Intake | Requirements / Implementation | Outcome `ready`, work type, mode, route, shaped ticket, risk tier, sources cited, open questions | Issue or tracker ticket, PRD, SRS IDs |
| Intake | Product definition | A request too large for one ticket, classified as an epic, with its source and the decision it needs | Issue or tracker ticket, roadmap bet, strategy brief |
| Product definition | Project planning | Accepted PRD: outcome, audience, scope and non-goals, first slice, milestone order, open decisions and owners | PRD, research report, product feedback analysis |
| Project planning | Requirements | The milestone in focus, its outcome and entry criteria, the PRD sections it rests on | Project plan, PRD |
| Project planning | Implementation | Milestone readiness answer, ticket in the work-order shape with SRS IDs, design sections, screens, acceptance, dependencies and risk tier | Project plan, issue or tracker ticket |
| Requirements | Design | Actors and permissions, behavior, observable acceptance, constraints, open decisions | SRS or ECR requirements/acceptance, PRD, issue, research report, product feedback analysis |
| Requirements analysis | Implementation | Requirement IDs ready for implementation, acceptance, the settled design choices they depend on, test seam | SRS or ECR requirements, issue |
| Design | Project planning | The milestone's accepted SDD sections, ADRs, screens and interfaces, and the accepted validation evidence for each component type, ready for the readiness check and tickets | SDD, ADRs, design spec, API specification, prototype, contract probe, evaluation set, usage examples |
| Design | Implementation preparation | Decision, affected components and types, alternatives, linked design artifacts, seam, validation, start/blocked | Design proposal, design specification, data model, C4/sequence/state views, RFC/ADR |
| Implementation preparation | Implementation | Ordered increments, dependencies, verification per slice, migration and rollback | ECR implementation strategy, implementation-preparation reference, issue |
| Implementation | Testing | Actual revision, changed behavior, protected behavior, planned checks, deviations | Code/tests, ECR implementation/verification, PR |
| Implementation | Review | Diff range at a head revision, spec or its absence, standards, risk tier, checks already run | PR, ECR implementation section, issue |
| Review / testing | Implementation | Findings in the [four-part shape](review-findings.md#the-four-parts) at the checked revision, returned inside the implement, test and review loop | Review findings, test evidence, PR |
| Testing | Deployment | Checked behavior, evidence, findings, gaps, risk, readiness | ECR verification, PR, test evidence |
| Deployment | Maintenance | Target, rollout, recovery, signals, runbook/SLO updates, observed state | Release note, deployment record, runbook, signal contract |
| Maintenance | Incident / learning | Impact, response, recovery evidence, open questions | Incident record, operations review, runbook |
| Incident | Postmortem | Timeline, impact, response, recovery, preserved evidence | Incident record, logs/signals, runbook |
| Postmortem | Intake | Causal analysis, actions as follow-up work items, changed assumptions, owners; the backfilled ECR of an emergency fix | Postmortem, action register, ECR/decision |
| Design | Intake | For a spike: the answer, proposed or accepted, its evidence and the new work items it implies | Research report, ADR, work items; SDD section when the design changes |
| Any reopen | Earlier phase | What changed, invalidated premise, dependent work, pause/authority | Design proposal/ECR/decision, verification evidence |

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
