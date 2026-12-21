---
name: raise-capital
description: >-
  Prepares a fundraise around a milestone: round size, instruments, investor pipeline, data room
  and runway. Use for raising money, investors or dilution.
user-invocable: true
metadata:
  kind: activity
  domain: product
  phase: commit
  scope: generic
  invocation: both
---

# Raise capital

Decide whether to raise, how much, for which proof and on what terms the company can live with. Stop at a capital decision with its milestone, evidence and terms. Capital is a strategic constraint, not a scoreboard.

Use [business strategy](../business-strategy/SKILL.md) as the logic owner. Apply [capital and finance](../business-strategy/references/capital-and-finance.md). Connect the round to [financial scenario modeling](../business-strategy/references/financial-scenario-modeling.md), [revenue quality and unit economics](../business-strategy/references/revenue-quality-and-unit-economics.md) and, where valuation matters, [valuation framework](../business-strategy/references/valuation-framework.md). Record it with the [capital plan](../business-strategy/assets/capital-plan.md).

## At a glance

- **First:** Frame whether to raise, how much and for which milestone, and gather cash, runway, the accepted strategy and the cap table.
- **Produces:** A capital plan: readiness gaps, milestone, round size, use of funds, runway, instruments and investor pipeline.
- **Stops at:** The capital plan and readiness decision. It gives no legal, tax or securities advice, and contacts no investors without authorization.
- **Next:** `model-finances`, `set-strategy` or `build-strategic-roadmap`.

## Own the request

Frame the decision: whether to raise now, how much, from whom, for which milestone and by when the next raise must close. If the request is only to size a round, say what that assumes about readiness.

## Inputs

- current cash, burn, runway and obligations;
- the accepted strategy and the operating plan it implies;
- evidence on customer, retention, economics and route to market, plus cap table, instruments, governance and constraints on dilution and control.

## Work

1. Assess readiness against the evidence investors will test: market, wedge, demand, repeatable route, economics, team and use of funds. Name the gaps plainly rather than compensating with narrative.
2. Define the milestone the round buys — retention, a repeatable channel, a technical or regulatory proof — and the evidence it should produce.
3. Size bottom-up from the plan to that milestone: operating cost, working capital, contingency, expected receipts. Convert to runway and dilution. Check hiring ramp and sales-capacity limits.
4. Compare instruments on economic and control effects: safe, priced round, note, venture debt or revenue-based financing. Terms are jurisdiction-specific. The signed documents govern.
5. Build the investor pipeline as a staged process with thesis fit, warm path, conversion and cycle time, and check the data room and metric definitions for consistency with the model.
6. State the runway, the month by which the next raise must close, the two or three sensitivities that most change the plan, and what would change the decision.

## Output

- readiness assessment and gaps;
- milestone, round size, use of funds and runway;
- instrument comparison with economic and control implications;
- investor pipeline, next actions, data-room readiness, model assumptions, sensitivities and the next-raise deadline.

## Stop and hand off

Stop at the capital plan and readiness decision. Do not provide legal, tax or securities advice, promise a valuation, or contact investors without explicit authorization. Hand the underlying model to [model-finances](../model-finances/SKILL.md), a strategy change to [set-strategy](../set-strategy/SKILL.md), and capital-driven scope choices to [build-strategic-roadmap](../build-strategic-roadmap/SKILL.md). Then [close with a question](../business-strategy/SKILL.md#close-each-activity-with-a-question): show what you recorded and where, and ask whether to continue to the activity that fits the result or change the record.

## Composition

- **Communication.** For the pitch narrative, investor deck and data room documents, use installed documentation and presentation expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
