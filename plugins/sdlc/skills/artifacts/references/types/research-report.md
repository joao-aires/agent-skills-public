# Research report: a decision-oriented answer

A research report answers a bounded question and supports a decision. It owns the inquiry and its recommendation. It is not a reading list, a diary of investigation, an ECR, a PRD or an implementation plan. It may end at a recommendation or a decision request; if implementation follows, the ECR owns that change and its release evidence.

| Field | Value |
| --- | --- |
| Set | Supporting record (decision support) |
| Standard | None; this reference is the shape |
| Answers | What do we recommend for this question, and how well does the evidence support it? |
| Absorbs | Option comparison, probe results, source review, technology spikes |
| Default home | Engineering workspace; application repository `docs/research/` when the project has no engineering workspace, or when the report is durable project knowledge and that home is authorized |
| Status | Question, recommendation proposed, decision requested, accepted |
| Written by | `research`; opened by `intake` as a spike's work record |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The report is complete when a reader can find the question, the recommendation, the strongest evidence, the alternatives and the remaining decision without reading the raw probe.

## Reader questions

A decision owner must be able to answer:

1. What question was asked, and why does it matter now?
2. What is the recommendation, how confident is it, and what decision does it support?
3. What evidence was observed, from which sources and revisions, and what is only documented or assumed?
4. Which alternatives were considered, and on what dimension were they rejected?
5. What are the limits, assumptions and conflicting evidence?
6. What remains open, who owns the decision, and what evidence would settle it?

## Contract

This record is the [work record](../../../system/references/transitions.md#the-work-record) of a spike: when it is, the route line shown in the template sits directly under its title, and every step on the route updates it.

```markdown
# Question

Route: spike — intake ✓ → analyze ▸ → design
Situation: browser page (frontend); data from an external API; TypeScript

## Recommendation
The recommended option, its confidence, and what would change it.

## Evidence
What was observed, at which revision and environment, with links to the
probe source, output or primary sources.

## Alternatives
Credible options compared on the same dimensions, with the main limit of each.

## Limits
What the evidence does not establish, and which assumptions remain.

## Open decision
The decision still needed, the owner, and the next evidence that would settle it.

## References
Primary sources, runnable evidence, and the ECR if work follows.

## Sources and expertise
One row per section above: the skill or source consulted, or "not applicable" and why.

## Expertise by step
One line per step: the subjects it searched, the skills it loaded, and any found but not loaded, with the reason.
```

Section rules:

- **Question.** State the question, its scope and the decision the report supports. A report that answers "tell me about X" without a decision is usually a note.
- **Recommendation.** Separate the recommendation from the evidence. State confidence and the condition that would reverse it. Do not present a proposed recommendation as accepted.
- **Evidence.** Distinguish documented capability, observed behavior and interpretation. Give the exact revision, environment, command or probe, and result. Link the runnable evidence or place it after the decision material.
- **Alternatives.** Compare viable options on the dimensions that could change the decision. Explain the main limit of each and why the recommendation fits the stated constraints.
- **Limits.** State what the probe does not establish and what was not investigated. A local single-host experiment does not establish multi-host behavior; a simulated receiver does not establish the real provider contract.
- **Open decision.** Name the decision, its owner and the evidence that would settle it. Do not invent approval.
- **References.** Link primary sources and the probe source and output. Use the [link rules](../quality-bar.md#4-resolvable-navigation).

Do not add implementation, verification or release sections to look complete. If the inquiry turns into a change, create or update the ECR and link the report.

### Status and evidence

A report moves from question to recommendation proposed to decision requested to accepted. It does not claim implementation, release or production behavior. The recommendation stays proposed until its owner accepts it.

## Write it well

Put the recommendation and its confidence near the top. Separate observed evidence from inference and opinion. Cite primary sources rather than a summary of them. Record the probe environment and revision whenever behavior was observed. Keep the report proportionate to the question. If the evidence is insufficient, say so and name what would settle it.

Use a research report for a standalone inquiry. If the research supports an existing change, link or summarize its conclusion in that change's [ECR](ecr.md) rather than writing a second narrative. When existing user evidence drives a product decision, a [product feedback analysis](product-feedback-analysis.md) owns that evidence and the report links it.

Common failures:

- a literature review with no recommendation;
- a recommendation with no evidence or alternatives;
- observation mixed with speculation;
- outdated or secondary sources;
- contradictory evidence ignored;
- a local probe presented as production behavior;
- no owner for the open decision;
- confident language for weak evidence.

## Readiness checks

Read the report as the decision owner would:

- Can you state the recommendation and why without opening the raw probe?
- Is the confidence stated, with the condition that would reverse it?
- Is the evidence traceable to sources and revisions, and is it current?
- Are observed results distinguished from documented or assumed behavior?
- Are the alternatives fairly represented on the same dimensions?
- Are the limits, assumptions and disagreements visible?
- Are the next decision, its owner and the settling evidence clear?

## Handoff

The decision owner needs the recommendation, evidence, alternatives, limits and open decision. If the research supports an existing change, link or summarize the conclusion in that change's ECR. See [handoff](../../../system/references/handoff.md).

## Example

> **Question.** Can the webhook consumer deduplicate work across process restarts and independent workers on a modest single host, without committing to a new external service?
>
> **Recommendation.** Use a durable local receipt and a dispatch intent in SQLite for a single-host installation. The recommendation is proposed; the real receiver's idempotency and lookup contract must be confirmed before acceptance.
>
> **Evidence.** In a local probe at fixture `consumer@<full-sha>` ([commit](https://example.invalid/consumer/commit)), an in-process map lost identity after restart. Replaying an unkeyed send produced two effects. A durable SQLite claim with a unique event key produced one effect across eight concurrent attempts and a reopen. A simulated receiver that enforced a stable key reduced two delivery attempts to one effect. The probe source and output are linked below.
>
> **Alternatives.**
>
> | Option | Fit | Main limit |
> | --- | --- | --- |
> | In-process map | One disposable worker | Restart and independent workers lose shared identity |
> | SQLite on one host | Durable local volume, modest concurrency | Writer contention, volume recovery and multi-host coordination need testing |
> | Existing relational database | Multiple hosts and managed recovery | Availability, failover and operational ownership depend on the actual deployment |
>
> **Limits.** The probe is local and single-host. It does not establish the real receiver's idempotency-key scope, retention or conflict behavior, PostgreSQL performance, power-loss behavior or restore guarantees. The simulated receiver is not the production provider.
>
> **Open decision.** The integration owner must confirm key scope, expiry and lookup semantics. The service owner must decide the ambiguous-send outcome if the receiver cannot deduplicate. The recommendation remains proposed until those decisions are recorded.
>
> **References.** [Probe source](https://example.invalid/probe), [raw output](https://example.invalid/output), [receiver idempotency documentation](https://example.invalid/docs). If implementation follows, the ECR will own the change and release evidence.
