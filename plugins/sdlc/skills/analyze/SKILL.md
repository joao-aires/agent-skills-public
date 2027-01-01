---
name: analyze
description: >-
  Turns a request into testable requirements with stable IDs and acceptance in the SRS or ECR.
  Use for what a feature must do, who may do what, edge cases or quality targets.
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: requirements
  scope: generic
  invocation: both
---

# Analyze

Turn a request into agreed behavior, constraints and observable acceptance, and stop at requirements ready for design or implementation. Analyze does not choose the solution or write code.

Read [system](../system/SKILL.md) for scope and stopping point. Apply [requirements-engineering](../requirements-engineering/SKILL.md) for the analysis method and [domain-modeling](../domain-modeling/SKILL.md) when acceptance depends on a term or a boundary.

## At a glance

- **First:** name the change as the focus, the document and section you will write and the approach, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) on the work record's `Profile:` line and the sections you will write: interaction decisions for an interface; state, ownership and recovery for a service; quality targets for each software type. Show the list and load what applies.
- **Produces:** requirements with stable IDs and observable acceptance, in the [SRS](../artifacts/references/types/srs.md) or section 3 of the [ECR](../artifacts/references/types/ecr.md#3-requirements-and-acceptance), each document ending with its `## Sources`, and this step's line under `## Expertise by step`. For a spike, the question, options and evidence for the research report.
- **Stops at:** the requirements and a disposition, shown to the user and accepted only on their answer. No solution choice and no code.
- **Next:** Load the `design` skill, on every route that runs analysis in full; skipping it is a change of route, said out loud. Open scope or priority goes back to the `define` skill.

## Choose the document

- **SRS.** Write to the [software requirements specification](../artifacts/references/types/srs.md) when the product has one, or when it is warranted: a new product, a requirement other changes will cite, or a set of quality targets that outlives one change. The ECR then cites the SRS IDs and records only the deltas.
- **ECR requirements section.** Otherwise write section 3 of the [ECR](../artifacts/references/types/ecr.md#3-requirements-and-acceptance). Use the compact form for a small local change and the full form when the change spans areas, dimensions or a surface obligation.

The [ECR reference](../artifacts/references/types/ecr.md#requirement-ids) owns the requirement ID and acceptance rules for both. Resolve the home with [artifact homes](../artifacts/references/homes.md) before writing, and read [project-conventions](../project-conventions/SKILL.md) for project constraints. When the next contributor needs a ticket, use the [issue reference](../artifacts/references/types/issue.md).

## Follow the route's depth

The request's [work type](../system/references/work-types.md) sets how deep analysis goes, and the accepted documents set the mode:

- **Build.** No accepted SRS covers the area, as for an epic's milestone. Elicit and specify, and write or extend the SRS; its requirements start proposed and are accepted milestone by milestone. Add the sections the components' software types require, from the requirements row of the [documents by phase and software type](../artifacts/references/catalog.md#documents-by-phase-and-software-type) table, such as accessibility and performance targets for a frontend or quality thresholds for an AI component.
- **Change.** The SRS covers the area. Find the requirement IDs the change adds or alters, edit them in place in the same pull request as the code, and list each edit in the ECR.
- **Spike.** State the question, the options and the evidence that would decide between them, and gather it with [research](../research/SKILL.md) for the report `design` closes the spike with. Write no requirements for the answer itself.
- **Light check.** For a bug, an improvement or a ticket that `plan` cut, the route asks only for confirmation, and the step before analysis makes it, as [intake](../intake/SKILL.md) describes; analyze is not loaded. When the user asks for analysis of such work anyway, make the check, record "no requirement impact" or the impact found, and stop. Real impact goes back to `intake` to reclassify the request.

## Choose the approach

| Approach | Use when | Read |
| --- | --- | --- |
| **Elicit** | The need, actors, quality targets or acceptance are uncertain and must be drawn out of people or evidence | [Elicitation](references/elicitation.md) for document-grounded interviews and asynchronous questionnaires |
| **Synthesize** | A conversation, decision or brief already settled the behavior and needs to become requirements | [Synthesis](references/synthesis.md) for the conversation-to-requirements checklist, what to omit and acceptance mapping |

Say which approach you are using. A request can start by synthesizing and switch to eliciting for one open area. When a current [product feedback analysis](../artifacts/references/types/product-feedback-analysis.md) exists, use it as evidence and link its findings, limits and open questions instead of re-deriving them.

If the conversation settled a technical design rather than behavior, it becomes a design record through `design` in its Decide mode, not a requirements set. If outcome, scope or priority is still open, that is `define` work.

## Establish the change

Read the request alongside the code or documentation for the behavior being changed. Trace how the user reaches that behavior, what the application does today and where the requested result differs. This often answers questions that would otherwise go back to the user.

Describe the change in the user's terms: who needs to do what, why the present behavior is insufficient, and what a successful result lets them do. Include what must stay unchanged. Where the request names a solution, find the need it serves before treating its details as requirements.

Resolve implementation facts from the repository. Ask the user only about choices they alone can settle, such as which users may act or whether existing behavior should change. For a reversible assumption, state it and what depends on it.

## Write the requirements

Use [minimal change](../system/references/proportion.md#add-the-least-solution) to prefer existing behavior over new surface. Write requirements another contributor could implement without the conversation:

- the action, the conditions in which it is available, and the visible or stored result;
- what happens when the action is denied, cannot finish or is repeated, where that changes the promise;
- the screens, APIs, stored data and consumers that must agree, and the existing behavior that constrains compatibility;
- how the result will be checked, with a check that observes the promised result rather than a function call.

For a consequential failure, establish what the consumer observes, whether effects may already have occurred and what recovery is allowed. These can produce both functional behavior and quality constraints. Use a matrix only when it makes several outcomes easier to compare.

For UI work, identify the interaction decisions; for backend work, the state, ownership and recovery. When implementation follows, agree the test seam as [synthesis](references/synthesis.md#agree-the-test-seam) describes.

Keep unresolved design choices visible. Requirements can be ready for design while still needing an architecture decision; they are not ready for implementation if that decision changes the promised behavior.

## Stopping point

Apply the requirement-quality boundary from [artifact assurance](../artifacts/references/assurance.md): each consequential actor, permission, failure or quality constraint and acceptance has coherent evidence, and nothing contradicts accepted decisions. Do not treat a proposed solution as a requirement. Each document you wrote ends with its `## Sources`, a row per section, and your line under `## Expertise by step` is filled; without them the requirements are not ready.

Return one disposition:

- **Ready for design.** Behavior, relevant quality constraints and acceptance are clear enough to evaluate solutions.
- **Ready for implementation.** Also, the design choices that change that behavior are settled.
- **Needs decisions.** Name the exact choice, why dependent work waits for it, its owner and the independent work that can continue.

Stop at the written requirements and the disposition. In unattended runs, return blockers instead of inventing product decisions. Then [ask the user to check the work](../system/references/transitions.md#ask-the-user-to-check-the-work): show the requirements and where they live, put each open choice (who may act, what happens on failure, which targets) as options with a recommendation, and ask specific questions. Requirements become `accepted` only on the user's answer; feedback revises them and you show them again. Then ask whether to continue with the next step named in [At a glance](#at-a-glance), and load its skill before doing its work.

## Composition

- **Discipline.** For interaction decisions in UI work, and for state, ownership and recovery in backend work, use installed interface design and service-contract expertise when they are available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
