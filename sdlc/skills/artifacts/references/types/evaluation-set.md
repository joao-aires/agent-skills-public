# Evaluation set: the cases and graders an AI behavior must pass

An evaluation set is the validation evidence for an AI component: the cases, graders and metrics the behavior must pass, with the scores a behavior prototype achieved against them before the feature is built. It lets the user judge quality on evidence rather than a demo. The [test plan](test-plan.md) records the evaluation sets and gates for the product; this document holds one set and its first scores.

| Field | Value |
| --- | --- |
| Set | Validation evidence for an AI component |
| Standard | None formal; cases with expected behavior, graders (deterministic checks, rubric or model judge) and metrics with thresholds |
| Answers | Does the planned AI behavior meet its quality bar on representative and adversarial cases, and how do we know? |
| Absorbs | Cases, graders, metrics and thresholds, the behavior prototype's configuration and scores, failure analysis |
| Default home | `evals/` in the application repository, linked from the test plan's evaluation sets |
| Status | draft, proposed, accepted, superseded |
| Written by | `design`, before `plan` calls the milestone ready; `test` reuses the set as a regression gate |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

The user, and later the implementer and tester, must be able to answer:

1. Which task and quality bar does the set measure?
2. Which cases does it hold, including refusals, edge cases and attacks?
3. How is each case graded, and how far can a grader be trusted?
4. What did the behavior prototype score, at which model, prompt and context?
5. Is the bar met, and is this set accepted as the regression gate?

## Contract

```markdown
# <Feature> evaluation set

## Task and quality bar
The task, the output contract and the threshold per metric that counts as good enough.

## Cases
Representative, edge, refusal and adversarial cases, with their source and expected behavior.

## Graders
Deterministic checks, rubrics or model judges per metric, and how each judge was calibrated.

## Behavior prototype
Model, provider, prompt and context revision, tools and their authority, and how to rerun it.

## Scores
Per metric and per case group, against the threshold, with cost and latency.

## Failure analysis and revisions
The failing cases, their cause, what changed, and the scores after the change.

## Limits
What the set does not cover, and the conditions that would invalidate the scores.

## Sources and expertise
One row per section: the skill or source consulted, or "not applicable" and why.
```

## Write it well

**Start from the task, not the model.** The cases come from real or realistic user inputs and from the failures that would hurt most: wrong facts, unsafe actions, leaked data, missed refusals.

**Grade with the cheapest trustworthy grader.** Prefer deterministic checks. Use a rubric or a model judge only where a check cannot decide, and calibrate the judge against human labels on a sample.

**A demo is not evidence.** Report scores over the whole set, with the failing cases visible, and keep the prototype configuration so the scores can be reproduced.

**Keep the set.** Unlike other validation evidence, the evaluation set outlives the design: it becomes the regression gate that `test` runs on every change to prompts, models, context or tools.

**Common failures:**

- a handful of happy cases chosen after seeing the output;
- an uncalibrated model judge treated as ground truth;
- scores without the model, prompt and context revision;
- no refusal, adversarial or data-leak cases.

## Readiness checks

| Check | Question |
| --- | --- |
| Bar | Is there a threshold per metric, agreed with the user? |
| Cases | Are edge, refusal and adversarial cases present beside representative ones? |
| Graders | Is each grader named, and each judge calibrated? |
| Reproducible | Can the scores be rerun from the recorded configuration? |
| Result | Do the scores meet the bar, or is the gap an accepted limit? |
| Acceptance | Did the user accept the set and the scores? |

## Handoff

`plan` needs the accepted set and scores before calling the milestone ready. Implementation runs the set as it builds, and `test` uses it as the regression gate recorded in the test plan. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Support-answer drafting evaluation set

## Task and quality bar
Draft a reply from the help center. Bar: grounded ≥ 0.95, correct refusal ≥ 0.98, p95 latency ≤ 4 s.

## Cases
120 cases: 80 real tickets (anonymized), 20 out-of-scope, 20 prompt-injection attempts.

## Graders
Grounding: citation must resolve to a retrieved passage (deterministic). Tone: rubric, model judge
calibrated on 30 human-labeled cases (agreement 0.9).

## Behavior prototype
Model and prompt pinned in evals/support/config.yaml@9a0d1b2; retrieval top-5; no tools.

## Scores
Grounded 0.93 (below bar), refusal 1.00, p95 3.1 s.

## Failure analysis and revisions
7 ungrounded answers came from stale articles; retrieval now filters archived pages. Rerun: grounded 0.96.

## Limits
English only; no multi-turn cases.

## Sources and expertise
| Section | Consulted |
| --- | --- |
| Graders | Installed AI evaluation skill; provider documentation on model judges |
| Cases | The support ticket export; no installed skill covers case selection |
```
