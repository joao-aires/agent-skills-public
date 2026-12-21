# Architecture decision record (ADR): one durable decision

An ADR records one consequential decision that must outlive the change: the context that made it necessary, the alternatives, the choice and its consequences. A product decision record (PDR) applies the same shape to a product choice. Together the records form the product's decision log, a standing document. An ECR or RFC may hold the exploration; the decision record keeps the accepted choice. It is durable memory for future maintainers, not a design document or a meeting note.

| Field | Value |
| --- | --- |
| Set | Standing document (the decision log) |
| Standard | Nygard ADR format; MADR is a compatible alternative |
| Answers | What was decided, why, and what follows from it? |
| Absorbs | Decision context, considered options, rationale, consequences, supersession history |
| Default home | Application repository `docs/decisions/`; the engineering workspace while the decision is still proposed |
| Status | proposed, accepted, superseded, deprecated |
| Written by | `design` (decide mode); any activity that makes a consequential decision proposes one |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The record is complete when a future reader can understand the decision, the alternatives, the consequences and when to revisit it.

## Reader questions

A future maintainer must be able to answer:

1. What decision was made?
2. What context, constraints and forces shaped it?
3. Which alternatives were considered, and why were they rejected?
4. What consequences follow, including the negative ones?
5. Who decided, and when?
6. Is the decision active, superseded or deprecated?

## Contract

```markdown
# Decision title

- **Status:** proposed | accepted | superseded | deprecated
- **Date:**
- **Owner:**
- **Supersedes / superseded by:**

## Context
The situation, constraints and forces that made a decision necessary.

## Options considered
The credible alternatives and the main trade-off of each.

## Decision
The chosen option, stated directly.

## Consequences
What becomes easier, what becomes harder, and what must change as a result.

## Links
Affected requirements, design, code, tests, diagrams and the ECR or RFC.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Section rules:

- **Title.** Name the decision, not the topic. "Use SQLite WAL for the local durable queue" is a decision; "Database choice" is not.
- **Status and ownership.** State one status and the decision owner. Record the date the decision was accepted, not the date the document was last edited.
- **Context.** Explain the forces and constraints so a reader understands why the decision was needed without reading the whole ECR.
- **Options.** Include the credible alternatives and the main limit of each. Do not invent alternatives that were never considered; if the rationale is unknown, mark the gap.
- **Decision.** State the choice directly, in the active voice. Do not bury it in the context.
- **Consequences.** Include positive and negative consequences, risks, affected boundaries, migration or compatibility work, follow-up, and what would trigger a revisit.
- **Links.** Link the affected requirements, design, code, tests, diagrams and the ECR or RFC. Use the [link rules](../quality-bar.md#4-resolvable-navigation).

### Status, immutability and supersession

- **Proposed** means the decision is under consideration. Once the decision is taken, accept the record. An ADR left proposed after the decision is taken is a readiness gap: work that depends on it rests on an unrecorded choice.
- **Accepted** records are not rewritten when the decision changes. Create a new record that supersedes it, and update the old record's status and `Superseded by` link. Correct typos and broken links in place; do not rewrite the rationale to match a later choice.
- **Deprecated** marks a decision that no longer applies and has no replacement.
- A decision record does not claim implementation or verification. Link the work and its evidence.

This preserves the decision history a future reader needs to understand why the system looks the way it does.

## Write it well

**When to create one.** Create a decision record when an accepted choice is consequential, likely to be questioned later and must outlive the change. Examples: a service or data boundary, a persistence or consistency mechanism, a public contract, a security or privacy trade-off, a provider commitment, or a product rule that constrains future work. Do not create one for every implementation detail; a reversible local choice belongs in the ECR or the code. During exploration a proposed decision may stay in the ECR, RFC or [design proposal](design-proposal.md); record it here when it is taken and durable.

**Structure and quality:**

- One decision per record.
- State the decision plainly near the top.
- Keep the context sufficient for a future reader who was not there.
- Record the real alternatives, not just the chosen one.
- Include the consequences you do not like; they are why the record matters.
- Keep it short enough to read in a few minutes.

**Relationships:**

- The ECR, RFC or design proposal owns the exploration, alternatives and proposed design.
- The decision record owns the accepted choice and its consequences.
- The [software design description](sdd.md) owns the implemented current state and links decision records rather than copying their rationale; its constraints chapter points here for the reasons.
- A product decision record uses this shape with product-specific context and consequences.

**Common failures:**

- a record that documents a meeting rather than a decision;
- no alternatives or consequences;
- a decision hidden in a long narrative;
- rewriting history after the fact instead of superseding;
- several unrelated decisions in one record;
- no owner or date;
- a record left proposed after the decision was taken;
- a record that claims implementation or verification.

## Readiness checks

Read the record as a future maintainer:

- Can you state the decision and why it was made?
- Do you understand the alternatives and the trade-off?
- Are the consequences, including the bad ones, explicit?
- Are the owner and acceptance date recorded?
- Is the status current, with no record left proposed after its decision was taken?
- Is the supersession relation clear in both directions?
- Does it link the evidence and the affected work?

## Handoff

The implementation and operations consumer needs the decision, context, alternatives, consequences and supersession relation. A decision record does not prove the decision was implemented; link the work and its evidence. See [handoff](../../../system/references/handoff.md).

## Example

> **Use SQLite WAL for the local durable queue**
>
> - **Status:** accepted · **Date:** 2026-11-13 · **Owner:** feature author · **Supersedes:** none
>
> **Context.** Producers need committed local acceptance and two independent same-host workers need one shared backlog. The change must preserve the zero-option in-memory API and cannot add an external service.
>
> **Options.** An in-process map cannot coordinate independent workers. Holding a write transaction across the receiver call would block all producers. A file-backed SQLite database with WAL and `synchronous=FULL` supports a committed local admission and a renewable claim without a separate service.
>
> **Decision.** Use an opt-in SQLite file, WAL mode and `synchronous=FULL`. Persist event identity, payload, completion and a renewable claim token and deadline. Use an atomic conditional update to claim work.
>
> **Consequences.** Producers can keep committing while deliveries wait. The database is a local durability boundary, not a multi-host guarantee. A receiver can still observe an ambiguous effect after a crash; receivers must deduplicate the stable event ID. Revisit if the deployment becomes multi-host or the receiver cannot deduplicate.
>
> **Links.** [ECR](https://example.invalid/ecr), [target sequence](https://example.invalid/diagram), baseline `queue@<full-sha>` ([commit](https://example.invalid/queue/commit)).
