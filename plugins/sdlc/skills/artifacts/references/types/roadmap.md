# Roadmap: sequence outcomes across changes

A roadmap coordinates several changes toward outcomes. It explains what direction the work serves, why the sequence is what it is, and what is committed, proposed, exploratory or deliberately deferred. It is not a feature list, a backlog, a release note or a change record. A product roadmap expresses product direction for a product, segment or journey. A strategic roadmap is a strategy record written before delivery work and is not this artifact.

| Field | Value |
| --- | --- |
| Set | Supporting record (product) |
| Standard | None formal; follows the outcome-based Now, Next and Later roadmap |
| Answers | Which outcomes are we pursuing, in what order, and how firmly is each one decided? |
| Absorbs | Horizons, commitment labels, confidence, capacity assumptions, deferred work, review cadence |
| Default home | Product or project workspace; application repository `docs/product/roadmap.md` when the team keeps product direction with code |
| Status | Draft, proposed, committed, superseded |
| Written by | Product management with `product-direction`. Delivery sequencing of milestones belongs to the project plan, not the roadmap |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

The roadmap owns the artifact: structure, evidence, confidence, sequencing and review. It records and sequences the direction it is given. It does not choose the strategy, accept a priority or authorize delivery; the product-direction decision belongs to its owners.

## Reader questions

A reader who was not in the planning conversation must be able to answer:

1. What outcomes are we pursuing, for whom, and what evidence or assumption supports each?
2. What is in the current horizon, and what is explicitly not yet?
3. In what order, and why does that order matter?
4. What must be true before an item can start?
5. What is committed, proposed, exploratory or deferred?
6. How confident are we, and what would change the answer?
7. Who owns each outcome or decision, and what capacity is assumed?
8. Which PRDs, ECRs or issues carry the work?
9. When will the roadmap be reviewed, and what triggers an earlier revisit?

## Contract

```markdown
# <Product> roadmap

## Horizon
Now, Next and Later, with what each horizon means for this product.

## Outcomes
The outcomes the sequence serves, with the evidence or assumptions behind them.

## Sequence
Ordered outcomes or work packages, with dependencies and prerequisites.

## Commitment
Committed, proposed, exploratory and explicitly deferred items.

## Confidence
Per outcome: the evidence behind it, what would change the sequence and its review trigger.

## Capacity
The assumed capacity and the constraint that makes the sequence feasible.

## Ownership
Outcome owners, decision owners and coordination points.

## Status and review
Document maturity, review cadence and the events that reopen the sequence.

## Links
PRDs, ECRs, issues and decisions that carry the work.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Section rules:

- **Scope.** State the product, portfolio or business area, the audience and the time horizon, in the title or the Horizon section.
- **Outcomes.** Describe the change in user, business or system terms, each with evidence or a labelled assumption. Do not list features without the outcome they serve.
- **Sequence.** Explain why the order matters: dependencies, risk, learning, capacity or commitments. A list without dependencies is a backlog.
- **Commitment.** Use explicit labels: committed, proposed, exploratory, deferred. Now, Next and Later is a horizon view, not a substitute for commitment. A roadmap item is not authorized implementation.
- **Ownership.** Name the owner or role when known. Do not invent commitments or dates.
- **Links.** Link the PRD, ECR or issue that carries each item. The roadmap summarizes and sequences; it does not duplicate the change record.

### Horizons and commitment are different axes

Now, Next and Later answer when we intend to look at an item. Commitment answers how firmly it is decided.

| Horizon | Typical content | What it must not imply |
| --- | --- | --- |
| **Now** | Work in progress or next in line, with named capacity and prerequisites | That every item will finish on a date |
| **Next** | Proposed outcomes being shaped, with dependencies and open decisions | That the order is locked or funded |
| **Later** | Exploratory or candidate direction, deliberately unscheduled | A promise, estimate or delivery commitment |

Apply commitment labels per item, independently of the horizon:

- **Committed:** accepted, resourced and scheduled.
- **Proposed:** a recommended direction awaiting a decision or capacity.
- **Exploratory:** a question or option being investigated, not a plan.
- **Deferred or not yet:** intentionally excluded now, with a reason and a trigger to reconsider.

A four-column table or a label per item is enough. A date is a commitment only when the owner and capacity behind it are real; otherwise it is false precision. Every deferred item states why it is not now.

### Status and evidence

Document status applies to the roadmap as a whole. A `committed` roadmap is the current direction its owners have accepted; it does not make every item committed. Keep per-item commitment labels separate from document status.

Evidence for a roadmap item is outcome evidence or a decision, not a shipped feature. A committed item can cite accepted direction, capacity and prerequisites. It cannot claim implementation or a released result; link release notes or change records for that.

Keep one current roadmap per product or programme in the established home. A second copy is not a competing authority. Update it when priorities, dependencies, owners or commitments change. When a commitment slips, record the change and its reason; do not rewrite history so the earlier commitment disappears.

## Write it well

Start with the outcome and its evidence, not the feature name. A feature entry earns its place by the outcome it serves. Name the audience or segment for each product outcome; "users" is not an audience. Separate observed evidence from assumption and conviction, and state confidence per outcome rather than once for the whole document.

Make prerequisites concrete: an accepted decision, a shipped dependency, a hire, a budget, a migration, a partner or a measured baseline. Show the capacity and constraint that make Now plausible; a roadmap that ignores capacity is a wish list. Prefer a few outcomes with clear boundaries over a long inventory. Mark deferred work and its revisit trigger, because silence is not a decision. Say at which revision the roadmap is current, and keep current, proposed and historical views distinct.

Set a review cadence that matches the planning rhythm: for example, a frequent check of Now, a periodic review of Next and a longer review of Later. Record the event triggers too: new evidence, lost capacity, a changed dependency, a missed commitment or a decision that invalidates an outcome. Review the sequence against actual progress.

Use a roadmap when several changes need shared sequencing or ownership, and link each ECR to the roadmap decision it serves. The [PRD](prd.md) owns product intent for one direction. The project plan owns delivery sequencing of milestones. The [ECR](ecr.md) and [issue](issue.md) own scope, acceptance and delivery.

Common failures:

- a feature list with no outcomes, audience or evidence;
- every item marked Now or committed, leaving no honest uncertainty;
- dates presented as commitments without owner, capacity or prerequisites;
- no dependencies, so the sequence is arbitrary;
- no capacity or constraint, so the plan cannot be resourced;
- deferred work silently dropped instead of labelled and explained;
- confidence stated once for the whole document, or not at all;
- a strategic direction document presented as a product roadmap, or the reverse;
- a roadmap used as authorization to implement or release;
- a missed commitment erased from the current revision;
- no owners or decision points, so nothing can be unblocked;
- no links to the change records that carry the work;
- a stale roadmap with no review cadence or revisit trigger;
- several competing copies of the same roadmap.

## Readiness checks

Read the roadmap as a product, delivery and engineering partner would:

- Can a reader state the outcomes and the evidence behind them without reading a feature list?
- Is the Now, Next and Later placement honest about commitment and confidence?
- Does the order follow from dependencies, risk, learning or capacity?
- Is the capacity assumption visible and plausible?
- Is what we are deliberately not doing as clear as what we are doing?
- Can each item be traced to an owner and a PRD, ECR or issue?
- Are the status, revision and review cadence current?
- Does the roadmap avoid claiming a decision or delivery result it does not own?

## Handoff

Delivery, product and requirements readers need the outcomes, the sequence and its rationale, prerequisites, commitment status, owners, deferrals and links to the carrying change records. Link the ECRs, PRDs and issues rather than copying them. Planning consumes the roadmap as direction and sequencing; change records and issues own scope, acceptance and delivery. A roadmap item does not authorize implementation, and a release record does not update the roadmap by itself. See [handoff](../../../system/references/handoff.md).

When new evidence or a changed constraint invalidates an outcome or its order, revise the roadmap and reopen the affected decision rather than running an outdated sequence.

## Example

> **Research workspace roadmap** (revision 4, committed; reviewed monthly, Now reviewed every two weeks)
>
> | Horizon | Outcome | Commitment | Confidence and evidence | Owner | Carried by |
> | --- | --- | --- | --- | --- | --- |
> | Now | Two-person teams share saved searches without retyping | Committed | Medium: 14 support requests in a quarter | Product lead | [PRD](https://example.invalid/prd), [ECR](https://example.invalid/ecr) |
> | Next | Teams see who changed a shared search | Proposed | Low: assumption from three interviews | Product lead | Not yet written |
> | Later | Public search galleries | Deferred | Not now: permission model must settle first; revisit when sharing ships | Product lead | None |
>
> **Capacity.** One product team; Now assumes no other committed work this quarter.
