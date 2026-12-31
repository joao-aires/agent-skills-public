---
name: plan
description: >-
  Plans delivery: milestones from the PRD, then readiness and tickets per milestone once its
  design is accepted. Use for milestones, "are we ready to build this?" or sequencing.
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: planning
  scope: generic
  invocation: both
---

# Plan

Plan the delivery of a product or a large initiative in rolling waves: draft rough milestones from the accepted PRD, then, once a milestone's design is accepted, check that it is ready and cut it into tickets. Stop at the planning result the request asked for. Plan writes no requirements, design or code, and it does not make the product decision.

Read [system](../system/SKILL.md) for scope and stopping point. The [project plan reference](../artifacts/references/types/project-plan.md) owns the shape of milestones, readiness answers and the ticket index; this skill owns how to reach them.

## At a glance

- **First:** name the mode you are in (milestones, readiness or breakdown), then run the [expertise search](../system/references/composition.md#search-expertise-per-section) on the work record's `Profile:` line, since the stack and platform change the size and order of the work. Show the list and load what applies.
- **Produces:** the project plan's milestone or work breakdown section, ending with its `## Sources`, and this step's line under `## Expertise by step`; a breakdown adds tickets in the work-order shape and a parallel plan.
- **Stops at:** the planning result shown to the user and accepted only on their answer. No requirements, design or code, and no tickets built.
- **Next:** After a milestone plan, load the `analyze` skill and then the `design` skill for the first milestone. After a breakdown, the tickets are built with the [`deliver`](../deliver/SKILL.md) skill, never directly; each ticket enters through the `intake` skill. Open scope or priority goes back to the `define` skill.

## Scope

Whether to pursue the work, its scope, first slice and milestone order belong to `define` and the accepted [PRD](../artifacts/references/types/prd.md); plan sequences what the PRD has accepted. Plan serves the [epic route](../system/references/work-types.md#routes) only. A single feature or bug never needs plan: ordering the work inside one ticket is part of `implement`.

## Choose the mode

| Mode | Use when | Stops at |
| --- | --- | --- |
| **Milestones** | An accepted PRD needs to become demonstrable steps | Rough milestones with outcome, entry and exit criteria, recorded in the project plan |
| **Readiness** | A milestone's design is accepted, or someone asks whether a milestone can start | Ready, ready with limits or not ready, with what is missing, loose ends and a recommendation |
| **Breakdown** | A milestone that is ready, or nearly ready, needs tickets | Slices and tickets in the work-order shape, ready for a tracker or a queue |

Say which mode you are in. A milestone usually passes through all three, with `analyze` and `design` between the milestone plan and the readiness check.

When a current [product feedback analysis](../artifacts/references/types/product-feedback-analysis.md) exists, use it as evidence for sequencing: link the analysis and its revision, and route findings that change product scope to `define`.

## Define milestones

A milestone is a group of slices that delivers a demonstrable outcome. For each, record in the project plan:

- **Outcome:** what a person can see or do when it is done, not a layer or a phase.
- **Entry criteria:** the documents that must be accepted (named SRS IDs and design sections, not "design ready"), the accepted [validation evidence](../artifacts/references/software-types.md#validation-evidence) for each component type the milestone touches, the decisions that must be closed (DEC- IDs, ADRs), and the accounts, environments and access that must exist.
- **Exit criteria:** the acceptance criteria (AC IDs) the milestone must pass and the [test plan](../artifacts/references/types/test-plan.md)'s gates for it.

Plan the next milestone in detail and later ones as outcomes, in the order the PRD gives. Detail a later milestone only when its turn comes and its design is accepted. For a new product, follow the [greenfield foundation path](../system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline).

## Check milestone readiness

Answer "are we ready for this milestone?" by checking each entry criterion against the actual documents, decisions and access, using each artifact reference's readiness checks for the per-document part. Check the documents and sections each component's software type requires, from the [documents by phase and software type](../artifacts/references/catalog.md#documents-by-phase-and-software-type) table, and the accepted evidence for each type. A document marked Settled in the [project record](../system/references/project-record.md) counts as accepted, and each open correction there that is due now or before this milestone is an entry criterion. Missing evidence makes the milestone not ready, unless the user explicitly decided to skip it; record that decision as a limit with the user as the person who accepted it. Return:

- **Answer:** ready, ready with limits, or not ready, as the [readiness values](../system/references/ports/README.md#milestone-readiness) define them. "Ready with limits" names each limit and who accepted it.
- **Missing:** each criterion not met, with the document, decision or access it needs and its owner.
- **Loose ends:** proposed ADRs, open DEC- items and assumptions that do not block the start but must close before a later point; say which point.
- **Recommendation:** what to do next, such as start with the limits, close a named decision first, or write only the sections the milestone needs.

List what you checked. A "yes" without the checks is not an answer. Record the answer in the milestone's readiness field. `intake` applies the same vocabulary to one ticket; plan applies it to a milestone.

## Break a milestone down

Break the milestone into vertical slices, each crossing the layers it needs so it can be built, tested and shown on its own. Break each slice into tickets one person or agent can finish and verify. Write each ticket in the [work-order](../system/references/ports/README.md#work-order) shape the project plan and [issue](../artifacts/references/types/issue.md) references describe: goal, sources (SRS IDs, design description sections, screens, and the validation evidence it must match), acceptance, dependencies, its work type from the [ordered questions](../system/references/work-types.md#choose-the-work-type) (usually a feature, improvement or chore), risk tier, the paths it will probably touch, the interfaces it consumes and produces, and a capability tier and check. A ticket that cannot cite its sources is not ready; return the gap instead of inventing the source. The touched paths are a starting write set that implementation refines.

Order tickets by dependency, with uncertain or constraining work early. Tickets that change the same shared state (a migration, contract, lockfile, generated file or standing document) are not independent: order them, move the shared change into an enabling ticket, or name an owner for it. Overlaps in ordinary files can run in parallel. End the breakdown with a short parallel plan: the critical path, the first ready batch with shared contracts and evidence enablers first, a step-by-lane table, the owner of each hotspot, and the trade-off chosen between elapsed time, tokens, conflicts and coordination cost. When several people or agents will build the milestone at the same time, read [parallel breakdown](references/breakdown.md#break-a-milestone-into-parallel-tickets).

Record the breakdown in the project plan's work breakdown section, with a tracker link for each filed ticket or the reason it is not yet filed. Filing tickets in a tracker needs authority. Preparation inside one ticket belongs to `implement`, through [implementation preparation](references/breakdown.md#prepare-implementation).

## Everyday planning work

| Need | Read |
| --- | --- |
| Order a backlog or choose between candidate work | [Backlog and prioritization](references/backlog-and-prioritization.md) |
| Size work, or reduce uncertainty before sizing it | [Estimates and spikes](references/estimates-and-spikes.md) |
| Report progress to stakeholders | [Status updates](references/status-updates.md) |

## Stopping point

Resolve the home with [artifact homes](../artifacts/references/homes.md) before writing, and use [coordination storage](../artifacts/references/storage/coordination.md) for persistence. If the home map is missing or ambiguous, say so rather than choosing a path.

Stop at the requested planning result, and [ask the user to check it](../system/references/transitions.md#ask-the-user-to-check-the-work). After a breakdown, show the milestones, the tickets, their dependencies and which steps run in parallel, the capability tier and check for each ticket, and a rough cost and duration with the assumptions behind them. Ask: "Is this the right way to execute it?" The plan becomes `accepted` only on the user's answer; feedback revises it and you show it again. After a milestone plan or a readiness answer, show that result the same way and ask the specific question it raises. Then ask whether to continue with the next step named in [At a glance](#at-a-glance), and load its skill before doing its work. After a breakdown that means loading `deliver`, which runs the ready tickets, each through `intake` and its own route; do not build the tickets in this session without it. A single ticket can go straight to `intake`.

## Composition

- **Stack.** For estimates, spikes and sequencing that depend on the affected technology, use installed stack expertise when it is available.
- **Discipline.** For domain depth that changes the size or order of the work, use installed discipline expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
