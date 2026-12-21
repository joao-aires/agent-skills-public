---
name: validate-idea
description: >-
  Decides whether a business idea deserves more investment, by premise triage or a designed
  experiment. Use when someone asks if an idea is worth pursuing or an assumption needs a test.
user-invocable: true
metadata:
  kind: activity
  domain: product
  phase: understand
  scope: generic
  invocation: both
---

# Validate an idea

Decide whether a premise or a live assumption deserves more investment, and stop at a recorded decision. The result is neither encouragement nor a bare test result.

Use [business strategy](../business-strategy/SKILL.md) as the logic owner. Frame the decision with [decision framing](../business-strategy/references/decision-framing.md) and keep evidence with the [research protocol](../business-strategy/references/research-protocol.md). Record the work with the [validation plan](../business-strategy/assets/validation-plan.md) or the [bet record](../business-strategy/assets/bet-record.md) when a durable record helps.

## At a glance

- **First:** Say whether you are in triage or experiment mode, and inventory existing evidence before proposing new work.
- **Produces:** A premise verdict with an assumption ledger, or a tested-assumption decision, in the strategy state and decision log.
- **Stops at:** The verdict or evidence-based decision. Triage runs no tests, and a pivot is proposed, not made.
- **Next:** `discover-customers`, `run-market-scan`, `set-strategy`, `review-strategy` or `build-strategic-roadmap`.

## Choose the mode

| Mode | Use when | Stops at |
| --- | --- | --- |
| **Triage** | A premise has not yet been challenged, or evidence is too thin to justify spending on a test | A go, investigate, park or stop verdict and an assumption map |
| **Experiment** | A premise survived triage and a named assumption needs behavioural evidence to settle a decision | An interpreted result and the decision it changes |

Say which mode you are using. Start in triage when no assumption map exists. Move to experiment only when the request authorizes the test's actions.

## Own the request

Convert the request into a decision: whether to invest further in this premise or assumption, for whom, by when, and what "further" would cost. A request to validate a fixed concept is a request to test the premise, not to confirm it. Do not start a test whose outcome cannot change anything.

## Inputs

- the premise, the customer and the outcome claimed, or the current thesis and assumption ledger;
- existing evidence and its limits: analytics, support and sales records, prior attempts, public sources and founder access;
- the constraint that makes timing matter: runway, a market window or a commitment already made;
- for an experiment, access to participants, instrumentation, product changes or commercial terms, plus the budget, window and decision owner.

## Triage

Read [idea validation](../business-strategy/references/idea-validation.md) for the premise challenge and assumption ledger.

1. State the premise in one paragraph: customer, circumstance, required behaviour change, mechanism, route to market and deadline. Name its weakest clause.
2. Inventory existing evidence before proposing new work. Classify fact, derived calculation, inference, assumption and unknown. Cite sources and dates.
3. Build a short assumption ledger for claims whose failure would change the decision: importance, confidence, evidence for and against, falsifier, cheapest next test and review date.
4. Check coherence: is the customer a reachable group with a budget owner, is the trigger real, is the behaviour change plausible, and does the route survive the economics?
5. Recommend **go**, **investigate** or **stop**, or **park** when the premise may become true later. State the evidence, opportunity cost and what would change the verdict.

Triage runs no tests. If evidence is too thin to judge, the verdict is investigate with a named next step.

## Experiment

Read [experiments and PMF](../business-strategy/references/experiments-and-pmf.md) for the test ladder, bars, evidence grades and retention reading.

1. Choose the lowest rung that can produce a decision-grade answer: existing evidence, behavioural interview, artifact, manual delivery, priced commitment, live experiment or scaling test.
2. Specify the test before running it: hypothesis, eligibility, treatment and control, primary metric and definition, baseline and source, observation window, confounds, cost and owner.
3. Precommit pass, partial and fail thresholds derived from the decision: an economic, strategic, comparative or learning bar. Record any later change to a bar and why.
4. Run only the work the request authorizes. Contacting users, adding tracking, changing live prices or shipping a pilot each need explicit scope.
5. Interpret with the correct evidence grade. Read retention and PMF by cohort and segment, checking definition, mix, survivorship, seasonality and expansion.
6. Recommend persevere, narrow, repackage, park or stop for these assumptions. State which assumption failed, what is retained and the next cheapest test.

## Output

- **Triage:** premise statement and weakest clause, evidence inventory with its limits, material assumptions with falsifiers and cheapest tests, and the verdict with reasoning, opportunity cost and review trigger.
- **Experiment:** test specification and precommitted bars, result with population, method, grade and limits, interpretation against the bar including failed and partial results, and the decision with what would reopen it.
- In both modes, the updated assumption ledger in the existing strategy state and decision log.

## Stop and hand off

Stop at the premise verdict or at the evidence-based decision for the tested assumptions. Do not rewrite the whole strategy from one test or scale acquisition before retention is understood. A pivot changes the strategy: propose it and hand it to [set-strategy](../set-strategy/SKILL.md).

Hand customer evidence gaps to [discover-customers](../discover-customers/SKILL.md), market questions to [run-market-scan](../run-market-scan/SKILL.md), a scheduled verdict to [review-strategy](../review-strategy/SKILL.md) and the next period's commitments to [build-strategic-roadmap](../build-strategic-roadmap/SKILL.md). Then [close with a question](../business-strategy/SKILL.md#close-each-activity-with-a-question): show what you recorded and where, and ask whether to continue to the activity that fits the result or change the record.

## Composition

- **Business and product.** For existing product analytics and feedback evidence, use installed product management and feedback analysis expertise when it is available.
- **Stack.** For adding tracking or shipping a pilot in the product, use installed expertise for the affected technology when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
