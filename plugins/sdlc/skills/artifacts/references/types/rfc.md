# RFC: a proposal with its own audience

An RFC is a substantive design proposal that needs its own review or decision process. It asks for a decision and gives reviewers enough context to agree, reject or request changes without reconstructing the conversation. A bounded feature keeps its design in the ECR solution-design section. Use an RFC when the proposal spans changes, needs reviewers outside the change, or must be decided before an ECR can proceed.

| Field | Value |
| --- | --- |
| Set | Supporting record (decision support) |
| Standard | None; common RFC practice |
| Answers | Should we make this change, given the current state, the alternatives and the consequences? |
| Absorbs | Current-state summary, target proposal, alternatives, impact analysis, open questions for the decision |
| Default home | Engineering workspace; the application repository's `docs/rfcs/` or `docs/decisions/` when the proposal is durable project knowledge |
| Status | draft, proposed, accepted, rejected |
| Written by | `design` |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The RFC is complete when a reviewer can understand the current state, the proposal, the alternatives, the consequences and the decision requested.

## Reader questions

A reviewer who was not in the conversation must be able to answer:

1. What problem or opportunity does this address, and what constraints shape it?
2. What exists today, at which revision or in which state?
3. Which components, teams or users are affected?
4. Which software types are affected, and what has been decided at the seam?
5. What exactly is proposed, including the denied and failure paths?
6. Which alternatives were considered, and why were they rejected?
7. What are the compatibility, migration, security, reliability, cost and operating consequences?
8. What decision is requested, from whom, and what remains open?

## Contract

```markdown
# Proposal title

## Status
Draft | proposed | accepted | rejected; owner and date.

## Problem and constraints
The situation, affected users or systems, and the constraints that shape the design.

## Current state
The existing behavior and architecture at a linked revision.

## Affected software types
Per component: frontend, backend, AI or library/CLI; designed or not affected;
and the seam decision when more than one type is involved.

## Proposal
The target behavior, boundaries, contracts and affected surfaces.

## Alternatives
Credible options and their trade-offs on the same dimensions.

## Impact
Compatibility, migration, security/privacy, reliability, performance, cost,
operations and failure behavior.

## Open questions
What still needs a decision, who owns it, and what evidence would settle it.

## Links
Requirements, baseline, target diagrams, ADRs, ECR and related changes.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Section rules:

- **Status and ownership.** State whether the proposal is a draft, under review, accepted or rejected, with owner and date. Name the decision owner.
- **Current state.** Link the baseline revision and the relevant architecture or contract. Do not describe a proposed system as current.
- **Proposal.** Describe the target behavior and boundaries, including the denied, failure, retry and migration paths that matter to the decision. Make the scope and non-goals explicit.
- **Alternatives.** Compare credible options on the dimensions that could change the decision. Explain why the proposal fits the constraints.
- **Impact.** Cover compatibility, migration, security and privacy, reliability, performance, cost, operations and recovery as applicable. Do not force irrelevant sections; say "Not applicable" with the reason.
- **Open questions.** Name each decision, its owner and the evidence that would settle it. Do not hide an unresolved decision inside an implementation detail.
- **Links.** Link the baseline, target diagrams, ADRs, ECR and related changes using the [link rules](../quality-bar.md#4-resolvable-navigation).

### Status

An RFC moves from draft to proposed to accepted or rejected. It never claims implemented or released. An accepted RFC is a decision, and its target remains proposed relative to implementation until the code lands. If implementation follows, the ECR owns the execution and verification evidence, and the current architecture documentation is updated only after the code lands. Keep the proposal stable during review and record material changes in a change log.

## Write it well

**Structure and quality:**

- Open with the decision you want, not the history of the idea.
- Separate the current state from the proposal.
- State the failure and migration consequences, not only the happy path.
- Link evidence; do not assert "this will scale" without a basis.
- If accepted, link the decision record and any implementation follow-up.

**Relationships:**

- The ECR owns the change if one is carried forward. A bounded feature's design belongs in its solution-design section.
- The RFC owns the proposal and its review when a separate audience or decision process is justified. It may carry a [design proposal](design-proposal.md) as its option analysis.
- System design expertise owns the design method: boundaries, contracts, failure and trade-offs. This reference owns the document's completeness and status.
- An [ADR](adr.md) owns a consequential accepted choice that must outlive the change. Link it from the RFC.
- The [software design description](sdd.md) owns the implemented state. The RFC's target views remain proposed until reconciliation.

**Common failures:**

- a proposal with no problem or current state;
- alternatives that are straw men;
- hiding migration, compatibility or operational cost;
- proposing a technology because it is popular;
- no named decision owner;
- an RFC that keeps changing during review without a change log;
- treating an accepted RFC as implemented behavior.

## Readiness checks

Read the RFC as a reviewer:

- Can you state the problem and the proposed change in one paragraph?
- Do you know what exists today, at which revision, and what would change?
- Are the affected software types and the seam decision stated?
- Are the alternatives real and fairly compared on the same dimensions?
- Are failure, denial, migration and operational consequences covered?
- Is the requested decision clear and owned?
- Is the evidence sufficient for the risk?

## Handoff

The design and implementation consumer needs the problem, current state, affected software types, proposal, alternatives, impact and open decision. An accepted RFC is a decision, not proof of implementation; link the implementation and verification separately. See [handoff](../../../system/references/handoff.md).

## Example

> **Proposal: durable local webhook queue with renewable claims**
>
> **Status.** Proposed; owner feature author; 2026-11-13.
>
> **Problem and constraints.** The in-memory queue loses pending work on restart and cannot coordinate two same-host workers. The zero-option memory API must remain usable, and no external service is authorized.
>
> **Current state.** `createQueue()` stores jobs in a process-local array and removes a job before invoking the receiver at `queue@<full-sha>` ([commit](https://example.invalid/queue/commit)). The current dispatch sequence is linked below.
>
> **Affected software types.** Library only; no frontend, backend service or AI component is affected.
>
> **Proposal.** Add opt-in `createQueue({ databasePath, leaseMs })` backed by a local SQLite file. Persist event identity, canonical payload, completion and a renewable claim token and deadline. Use an atomic conditional update to claim one available or expired job. Mark a claimed job running before invoking the receiver; release only the current owner's claim on failure.
>
> **Alternatives.** Holding a write transaction across the receiver call would block producers. A process-local lock cannot coordinate independent workers. A separate queue service adds an unauthorized operational dependency.
>
> **Impact.** At-least-once delivery; receivers must deduplicate the stable event ID after an ambiguous crash. A local file is a single-host durability boundary, not a multi-host guarantee. No public HTTP contract changes. Migration is not applicable; the persistent store is new and the memory path remains the default.
>
> **Open questions.** Whether the receiver can deduplicate. Owner: integration owner.
>
> **Links.** [ECR](https://example.invalid/ecr), [current dispatch sequence](https://example.invalid/current), [target sequence](https://example.invalid/target), [ADR](https://example.invalid/adr).
