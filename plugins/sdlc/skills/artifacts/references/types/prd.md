# Product requirements document (PRD): product intent, not an engineering record

A product requirements document (PRD), also called a product brief, explains why a product or change is worth doing, for whom, what outcome it promises and how success will be recognized. It owns product intent. It is not a feature list or an implementation plan, and it does not own design, verification or release evidence; those belong in the ECR, RFC and pull request.

| Field | Value |
| --- | --- |
| Set | Standing document |
| Standard | None formal; follows the common PRD structure: problem, audience, outcomes, scope, non-goals and success metrics |
| Answers | What problem are we solving, for whom, and how will we know it worked? |
| Absorbs | Personas and audience notes, value proposition, success metrics, non-goals, product risks |
| Default home | Product or project workspace; application repository `docs/product/` when the team keeps product documents with code |
| Status | Draft, proposed, accepted, superseded |
| Written by | `define` with `product-direction`; product management keeps it current |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The PRD is complete when a product or engineering reader can tell who the work is for, what outcome matters, what is excluded and what would change the priority.

## Reader questions

A product or engineering reader must be able to answer:

1. What problem are we solving, for whom, and why now?
2. What outcome or behavior should change?
3. What is in scope, and what is explicitly not?
4. How will we know it worked?
5. What constraints, dependencies and risks shape the choice?
6. Which decisions are open, and who owns them?
7. What evidence supports the problem and the promised outcome?

## Contract

This record is the [work record](../../../system/references/transitions.md#the-work-record) of an epic until `plan` writes the project plan: when it is, the route line shown in the template sits directly under its title, and every step on the route updates it.

```markdown
# Product outcome

Route: epic — intake ✓ → define ▸ proposed → plan
Situation: new product; components not chosen yet

## Problem and audience
Who is affected, what is costly or missing today, and the evidence.

## Desired outcome
What becomes possible for the user or business, in observable terms.

## Scope and non-goals
What this direction includes and what it deliberately excludes.

## Success signal
The product evidence that would show the outcome is working.

## Constraints and dependencies
Product, commercial, legal, platform or delivery constraints that shape the choice.

## Open decisions
What still needs a product decision, the owner, and the next evidence.

## Links
Research, strategy, roadmap, related briefs and any ECR that carries the work.

## Sources and expertise
One row per section above: the skill or source consulted, or "not applicable" and why.

## Expertise by step
One line per step: the subjects it searched, the skills it loaded, and any found but not loaded, with the reason.
```

Section rules:

- **Problem and audience.** Name the user or segment and the observed problem. Say why it matters now and what happens if nothing is done. Link research, support evidence, analytics or a decision record. Do not substitute a solution for the problem.
- **Desired outcome.** Describe what the user can do or what the business can observe. Do not invent metrics; if a success signal is unknown, mark it open.
- **Scope and non-goals.** State the smallest useful slice and what is deferred. This boundary keeps implementation from expanding.
- **Success signal.** Use existing evidence or an explicit proposed signal. Distinguish a measured baseline from a hypothesis, and a hypothesis from an accepted target.
- **Constraints and dependencies.** Include the product, commercial, legal, platform and delivery constraints that could change the decision, and the product risks. Do not silently accept an undisclosed obligation.
- **Open decisions.** Name the choice, its owner and the evidence that would settle it.
- **Links.** Link research, strategy, roadmap, related briefs and the ECR that carries the change. Use the [link rules](../quality-bar.md#4-resolvable-navigation).

### Status

A PRD moves from draft to proposed to accepted or superseded. It never claims implementation or verification. When product direction changes, keep the prior decision and link the replacement rather than rewriting history.

## Write it well

Lead with the problem and its evidence, not the solution. Keep implementation choices out unless they are constraints. If a solution is already accepted, say so and link the decision. Keep claims proportionate to the evidence and link the source. Use the users' own language rather than internal jargon.

Write a PRD when product direction, outcomes or scope span several changes or need independent product review. Keep a bounded feature's requirements and rationale in its ECR instead.

How it relates to other artifacts:

- Available product strategy and discovery expertise owns the product method: market, user, priority and value reasoning. The PRD owns the document and its completeness for readers.
- The [roadmap](roadmap.md) owns sequencing across changes.
- The [ECR](ecr.md) owns the engineering change: requirements, design, verification and release evidence. Link the PRD from the ECR; do not copy it in.
- A product decision record (PDR) owns a durable product decision. Use the [decision record contract](adr.md) with product context.

Common failures:

- a feature list with no problem or audience;
- "everyone" as the audience;
- success defined as "ship it";
- no non-goals;
- implementation detail presented as product intent;
- unsupported market or user claims;
- open decisions hidden or assigned to "the team";
- no link to the research or strategy the PRD depends on.

## Readiness checks

Read the PRD as a product, design and engineering partner would:

- Can a reader who was not in the conversation say who it is for and what problem it solves?
- Do product, design and engineering agree on the problem, audience and outcome?
- Is the scope small enough to act on and clear enough to say no?
- Are the non-goals explicit?
- Is the success signal observable, and is it marked as measured or proposed?
- Are the constraints and dependencies that could change the decision stated?
- Does each open decision have a named owner and a pointer to its evidence?
- Is the evidence strong enough for the decision being requested?

## Handoff

The requirements and design reader needs the audience, outcome, scope, success signal, constraints and open decisions. Link the PRD, research and strategy from the ECR rather than copying them. The next phase should start without re-arguing why the work exists. See [handoff](../../../system/references/handoff.md).

## Example

> **Saved-search sharing for a two-person research team**
>
> **Problem and audience.** The team maintains saved searches locally and cannot hand a curated set to a colleague. Today they copy queries by hand; the observed cost is repeated setup and inconsistent results.
>
> **Desired outcome.** A team member can share a saved search with a colleague who can open and run it without retyping the query.
>
> **Scope and non-goals.** In scope: one-to-one sharing of an existing saved search, with the owner's permission. Out: public galleries, team-wide defaults, cross-workspace sharing.
>
> **Success signal.** A shared search opens with the same query and filters, and the recipient can run it without contacting the owner. Proposed until measured.
>
> **Constraints and dependencies.** The existing saved-search model and permission boundary must be preserved. No new external service.
>
> **Open decisions.** Whether a shared search is a copy or a live reference; owner: product. Whether revocation is required in the first slice; owner: security.
>
> **Links.** [Research](https://example.invalid/research), [roadmap](https://example.invalid/roadmap), [ECR](https://example.invalid/ecr).
