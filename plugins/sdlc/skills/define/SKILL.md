---
name: define
description: >-
  Defines a new product or large initiative and stops at an accepted PRD. Use for a new product
  idea, work too large for one ticket, or what to build first and what is out of scope.
user-invocable: true
metadata:
  kind: activity
  domain: product
  phase: planning
  scope: generic
  invocation: both
---

# Define

Define a product or a large initiative, and stop at an accepted [PRD](../artifacts/references/types/prd.md). Define owns the product decision: whether to pursue the work, for whom, the outcome, the scope, the first useful slice and the order of milestones. It writes no software requirements, design, milestone plan or code.

Read [system](../system/SKILL.md) for scope and stopping point. Requests reach define through `intake`, which classifies a request too large for one ticket as an epic and routes it here; an accepted roadmap bet from strategy arrives the same way. Define is the second step of the [epic route](../system/references/work-types.md#routes).

## At a glance

- **First:** name the product or initiative as the focus, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) on the work record's `Profile:` line and the PRD sections you will write: audience and problem, outcome and success signal, scope, and business or pricing questions when commercial direction is open. Show the list and load what applies.
- **Produces:** the [PRD](../artifacts/references/types/prd.md), new or a section edited in place, ending with its `## Sources`, and this step's line under `## Expertise by step`.
- **Stops at:** the PRD shown to the user with each open decision as options; accepted only on their answer. No requirements, design, milestone plan or code.
- **Next:** Load the `plan` skill for the milestone plan once the PRD is accepted; when the recommendation is to investigate, a spike starts at the `intake` skill.

## Choose the mode

The mode follows the documents, not the size of the idea:

- **Build.** No accepted PRD covers the area. Write a new PRD, `proposed` until its owner accepts it.
- **Change.** An accepted PRD covers the product. Add or edit the section for this initiative in place, or write a feature PRD that links the product PRD when the initiative has its own audience.

## Decide what to pursue

Use the conversation, accepted strategy and product direction, repository facts and feedback as evidence. Reuse settled decisions and scale the investigation to what could change the decision. A personal tool needs a short purpose and scope; an uncertain commercial proposition needs evidence of demand.

- **Problem and audience.** The intended users, their job and current workaround, and what is missing. Separate observed facts from demand or revenue hypotheses. Use [product-direction](../product-direction/SKILL.md) for priorities, first slices and success measures.
- **Outcome and success signal.** What changes for the user when it works, and how that will be recognized.
- **Scope and first slice.** What is in, what is explicitly out, and the smallest slice that is useful on its own. Use [minimal change](../system/references/proportion.md#add-the-least-solution) before adding scope.
- **Feasibility.** Engineering takes part in the decision, not after it: constraints, dependencies and consequential claims such as licensing, pricing, platform or protocol. Verify the claims that could change the decision with [research](../research/SKILL.md). When feasibility depends on a question only evidence can answer, propose a time-boxed spike and keep the dependent commitment open.
- **Order of milestones.** The outcomes in the order they should be delivered, first slice first. `plan` turns them into the milestone plan; define names the order and the reason for it.

When a current [product feedback analysis](../artifacts/references/types/product-feedback-analysis.md) exists, use it as evidence: link the analysis and its revision instead of deriving its findings again.

Recommend proceeding, investigating or deferring, with the evidence, the open decisions and the next action.

## Write the PRD

The PRD holds the stakeholder requirements: what the product must achieve for whom, in the sense of ISO/IEC/IEEE 29148. The software requirements that refine it belong to the SRS, which `analyze` writes. Follow the [PRD reference](../artifacts/references/types/prd.md) for its contract and readiness checks, and resolve its home with [artifact homes](../artifacts/references/homes.md). If the home map is missing or ambiguous, say so rather than choosing a path.

Write the sections the first milestones depend on. Mark the rest "not yet needed" with the milestone that will need them. Keep proposals and accepted commitments distinct: a pricing, audience or platform choice stays proposed until its owner accepts it.

## Stopping point

Stop at the PRD, accepted by its owner or proposed with each open decision named, its owner and what waits on it. In an unattended run, return the proposed PRD and the open decisions; do not accept it on the owner's behalf.

Then [ask the user to check the work](../system/references/transitions.md#ask-the-user-to-check-the-work): show the PRD and where it lives, put each open decision (audience, scope, first slice, milestone order) as options with a recommendation, and ask specific questions about them. The PRD becomes `accepted` only on the user's answer; feedback revises it and you show it again. Once accepted, ask whether to continue with the next step named in [At a glance](#at-a-glance), and load that activity's skill before doing its work. When the recommendation is to defer, record the revisit trigger and stop.

## Composition

- **Business and product.** For positioning, viability and value capture when commercial direction is open, use installed business strategy expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
