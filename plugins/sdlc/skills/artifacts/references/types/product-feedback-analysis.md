# Product feedback analysis: evidence for a product decision

A product feedback analysis turns existing user feedback and product evidence into input for one decision. It records what was observed, what it supports and what remains uncertain. It is not a feature list, a sentiment report, a PRD, an ECR, a technology research report or an implementation plan, and it does not claim that a small sample represents everyone.

| Field | Value |
| --- | --- |
| Set | Supporting record (product evidence) |
| Standard | None; this reference is the shape |
| Answers | What does the existing user evidence support for this decision, and how strongly? |
| Absorbs | Feedback synthesis, usage and funnel readings, said-versus-did comparison, evidence limits and follow-up measures |
| Default home | Engineering workspace; application repository `docs/product/feedback/` when the team keeps durable product knowledge with code |
| Status | Draft, current, superseded |
| Written by | `run-product-feedback-analysis` |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The analysis is complete when a reader can find the decision question, the evidence and its limits, the supported findings, competing explanations and the recommended next decision without reopening every raw record.

## Reader questions

A product or engineering decision owner must be able to answer:

1. What decision does this analysis inform, and how will the result be used?
2. Which product, segment, time period and sources does it cover?
3. What evidence exists, how was it collected, and what limits apply?
4. What did users say, and what did they actually do?
5. Which outcomes, friction and unmet needs are supported, for whom, and at what confidence?
6. Which competing explanations remain, and what evidence distinguishes them?
7. What should happen next, who owns the decision, and what is still unknown?
8. Who owns the analysis, at which revision is it current, and what superseded it if anything?

## Contract

```markdown
# Decision question and intended use

## Scope
Product or area, affected segment, time period and sources covered; what is
excluded.

## Evidence sources, limits and confidence
Each source, its collection method, period, coverage and known gap. State
confidence per finding, not once for the whole document.

## What users said vs what they did
Reported statements and requests separated from observed behavior, usage or
outcomes, with source references. Note where they disagree.

## Observed outcomes, friction and unmet needs
Supported findings: what happens, to whom, why it matters, and the evidence
that establishes it. Keep hypotheses distinct from findings.

## Competing explanations
Plausible alternative causes, contradictory cases and the evidence that would
separate them.

## Implications and recommended next decisions
The response the evidence supports, the expected improvement, the observable
follow-up measure and the decision owner.

## Open questions and evidence gaps
Questions the current evidence cannot answer, the missing data, and the
authorized next step needed to obtain it.

## Status, owner and revision
Draft, current or superseded; owner; date and revision or source snapshot;
superseded-by link when replaced.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Section rules:

- **Decision question and intended use.** Name the decision: improve an interaction, investigate a problem, continue or stop an experiment, change scope or prioritize. State how the answer will be used and by whom. An analysis without a decision is a note.
- **Scope.** Give the product or area, segment, period and source set. Separate new and experienced users, plans, regions or cohorts when the evidence differs. State what was not examined.
- **Evidence sources, limits and confidence.** List each source with its collection method, period, denominator or participant count and known gaps. Distinguish representative data from convenience samples, support complaints and individual reports. State confidence per finding and what would weaken or reverse it.
- **What users said vs what they did.** Keep quotes, requests and interpretations separate from observed behavior, outcome attainment, drop-off or repeat use. A request for export is not evidence that export will improve the outcome. A usage count is not evidence that the behavior was useful.
- **Observed outcomes, friction and unmet needs.** Write findings as what happens, to whom, why it matters and which records establish it. Group by the difficulty or unmet outcome rather than by a requested feature. Count distinct people or accounts separately from repeated mentions. Keep important outliers.
- **Competing explanations.** Include the plausible alternatives: discoverability, reliability, a changed workflow, a different audience or a measurement gap. Note contradictory cases and the evidence that would distinguish the explanations. Do not force one cause.
- **Implications and recommended next decisions.** Recommend a response to the underlying difficulty, not automatically the requested feature. State the expected improvement, the observable outcome and when it will be assessed. Distinguish a supported recommendation from an experiment or investigation still needed. Name the decision owner when known.
- **Open questions and evidence gaps.** Record what the current evidence cannot settle and what authorized work would settle it. Do not propose contacting users, adding tracking or running an experiment unless that activity was requested.
- **Status, owner and revision.** State the current status, owner and the source snapshot or revision. Link primary sources, the source export or extract, and any PRD, roadmap or decision the analysis informs, following the [link rules](../quality-bar.md#4-resolvable-navigation).

### Status and evidence

An analysis moves from draft to current to superseded. It may support a proposed or accepted product decision. It does not accept a priority, promise implementation or prove that an outcome improved. Findings are only as strong as the recorded evidence and its limits.

When later evidence changes a conclusion within the same decision and period, revise the analysis and keep its history and status. When the decision or period changes, or a conclusion is replaced, create a superseding analysis with an explicit link and reopen the affected decision. Do not silently overwrite the evidence basis of an accepted decision.

Keep raw records available when durable. Do not paste personal data, credentials or unnecessary transcripts into the analysis; link the extracts or summarize them with an access note.

## Write it well

Put the decision question and the strongest supported finding near the top. Name the segment and period for every consequential claim; a frequent user's success does not show that a new user can start. Keep participant words, observed behavior and your interpretation in separate sentences or columns. Compare what people said with what they did; disagreement is evidence, not noise to resolve away.

For usage measures, state the denominator, time window and event definition, and explain missing events before interpreting a funnel. Label hypotheses as hypotheses. Describe the follow-up measure, and do not claim an outcome improved before it was measured. Keep one analysis per decision and period.

Write one when existing feedback or usage evidence should inform a product decision and its reasoning needs to outlive the conversation. A [research report](research-report.md) covers any bounded inquiry, including user research. When existing user evidence drives a product decision, this analysis owns that evidence and the research report links it. Requirements and design link the findings they rely on; they do not create a second evidence record.

Common failures:

- a dashboard summary with no decision question;
- a quote from the loudest customer presented as the population;
- a feature request treated as proof that the feature will help;
- usage counts or page views presented as usefulness;
- segments that behave differently aggregated together;
- a funnel without denominator, event definition or missing-data check;
- one cause asserted where several explanations remain plausible;
- findings mixed with recommendations and assumptions;
- confident language for a convenience sample;
- confidential records, personal data or credentials copied into the analysis;
- a plan that copies the findings instead of linking the analysis;
- surveys, user contact, tracking or experiments started without an authorized request.

## Readiness checks

Read the analysis as the decision owner would:

- Is the decision and its intended use explicit?
- Is the scope narrow enough to interpret, and are the limits visible?
- Can you tell what was said from what was done?
- Are the findings traceable to sources and separated from hypotheses?
- Is confidence stated per finding?
- Do the numbers have a denominator, period and definition?
- Are competing explanations and contradictory cases fairly represented?
- Is the recommended next step proportionate to the evidence?
- Are the open questions and the authorized way to settle them clear?
- Are the status, owner and revision current?
- Can a reader find the main finding and its limit without reopening raw records?

## Handoff

The product direction and planning reader needs the decision question, supported findings, limits, competing explanations, recommended next decision and open questions. The analysis stays the evidence authority. `define` or `plan` links the revision it used and summarizes only what the product decision, plan or ECR needs; it does not re-derive the analysis or keep a second evidence narrative. Requirements work links the findings that constrain behavior and acceptance. When the recommendation is accepted, the affected change record owns scope and delivery, and later evidence reopens that decision. See [handoff](../../../system/references/handoff.md).

## Example

> **Decision question and intended use.** Should the next small slice improve handover discovery for new shift leads, or add CSV export for experienced leads? The team has capacity for one small change this week.
>
> **Scope.** Internal handover tool; twelve shift leads; last four weeks; support messages, three supplied observations and the existing usage export. No data exists for four leads. Tracking was disabled for two accounts.
>
> **Evidence sources, limits and confidence.** Support messages and observations are a convenience sample, not a representative survey. The event export covers eight accounts and defines a reopen as every repeat, not one per handover. Completion and matching timestamps are missing. Confidence is moderate that new leads struggle to find earlier handovers; low that export would change the intended outcome.
>
> **What users said vs what they did.** Two experienced leads requested export and described pasting into chat. One new lead could create a handover when observed but could not find it on the next shift without help, and requested search. Another new lead requested notifications but had no observed session. In the export, 48 creates came from eight accounts and 31 reopens from five; reopens do not show whether the right handover was found.
>
> **Observed outcomes, friction and unmet needs.** Friction is concentrated in retrieving unfinished work on the next shift, especially for new leads. The evidence supports a discovery problem, not an export problem. Experienced leads already use saved browser links with no reported difficulty.
>
> **Competing explanations.** Poor discoverability, missing notification of the latest edit, or unfamiliar naming could each explain the new-lead reports. The single observed failure points to retrieval; notification has no behavioral evidence; naming has no direct evidence. A focused usability observation would separate them.
>
> **Implications and recommended next decisions.** Improve retrieval of recent handovers for new leads before adding export. Expected improvement: a new lead finds unfinished work without assistance. Follow-up: observe the same task after the change and check whether assisted retrieval drops. The product owner decides whether to fund the slice; export remains a candidate for a later analysis of experienced-lead outcomes.
>
> **Open questions and evidence gaps.** No evidence exists for four leads, and the reopen count cannot establish successful retrieval. Notification value remains untested. Obtaining more evidence would require an authorized observation or instrumented completion event.
>
> **Status, owner and revision.** Current; prepared by the product owner; evidence snapshot `handover-export@<full-sha>`, four weeks ending 2026-11-14. Supersedes no earlier analysis.
