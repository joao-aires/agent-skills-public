---
name: plan
description: >-
  Activity that plans delivery and stops at a recorded decision, milestone or breakdown:
  whether and what to pursue, milestones with entry and exit criteria in the project plan,
  whether a milestone is ready to start, and slices and tickets that cite SRS IDs, design
  sections and screens. Applies when the discussion turns to what to ship first, scope,
  sequencing, milestones, "are we ready to build this?", breaking work into tickets, the
  backlog, estimates or a status update.
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: planning
  scope: generic
  invocation: both
---

# Plan

Plan delivery: decide what to pursue, shape it into milestones, check whether a milestone is ready, and break it into tickets. Stop at the planning result the request asked for. Plan writes no requirements, design or code.

Read [system](../system/SKILL.md) for scope and stopping point. The [project plan reference](../artifacts/references/types/project-plan.md) owns the shape of milestones, readiness answers and the ticket index; this skill owns how to reach them.

When plan takes over, say so: name the focus (a decision, a milestone or a breakdown), the document and section you will write (the project plan's milestone or work breakdown section, the ECR overview, or a roadmap link) and the expertise you draw on. Product priorities stay with product management and the [roadmap](../artifacts/references/types/roadmap.md); plan sequences what product direction has accepted.

## Choose the mode

| Mode | Use when | Stops at |
| --- | --- | --- |
| **Decide** | Whether to pursue the work, its first useful slice or its feasibility is open | Proceed, investigate or defer, with the evidence and next action |
| **Milestones** | Accepted direction needs to become demonstrable steps | Milestones with outcome, entry and exit criteria, recorded in the project plan |
| **Readiness** | Someone asks whether a milestone can start | Ready, ready with limits or not ready, with what is missing, loose ends and a recommendation |
| **Breakdown** | A milestone that is ready, or nearly ready, needs tickets | Slices and tickets in the work-order shape, ready for a tracker or a queue |

Say which mode you are in. A request can pass through several, such as milestones, then readiness, then breakdown.

When a current [product feedback analysis](../artifacts/references/types/product-feedback-analysis.md) exists, use it as evidence: link the analysis and its revision, and route findings that change product direction to the product owner.

## Decide what to pursue

Use the conversation, accepted product direction, repository facts and feedback as evidence. Reuse settled decisions and scale the investigation to what could change the decision. Before adding scope, use [minimal change](../system/references/minimal-change.md).

- **Outcome and scope.** Who benefits, the problem or engineering outcome, what counts as success, the smallest useful slice and what to defer. Use [product-direction](../product-direction/SKILL.md) when user value, priority or the first slice is open.
- **Feasibility.** Constraints, current boundaries and dependencies that could change the decision. Carry solution choices that need deeper work into `design`.
- **Coordination.** Sequencing, prerequisites and owners when delivery spans several changes. Distinguish proposals from commitments.

Recommend proceeding, investigating or deferring, with the evidence, the open decisions and the next action.

## Define milestones

A milestone is a group of slices that delivers a demonstrable outcome. For each, record in the project plan:

- **Outcome:** what a person can see or do when it is done, not a layer or a phase.
- **Entry criteria:** the documents that must be accepted (named SRS IDs and design sections, not "design ready"), the decisions that must be closed (DEC- IDs, ADRs), and the accounts, environments and access that must exist.
- **Exit criteria:** the acceptance criteria (AC IDs) the milestone must pass and the [test plan](../artifacts/references/types/test-plan.md)'s gates for it.

Plan the next milestone in detail and later ones as outcomes. For a new product, follow the [greenfield foundation path](../system/references/greenfield.md).

## Check milestone readiness

Answer "are we ready for this milestone?" by checking each entry criterion against the actual documents, decisions and access, using each artifact reference's readiness checks for the per-document part. Return:

- **Answer:** ready, ready with limits, or not ready, as the [readiness values](../system/references/ports/README.md#milestone-readiness) define them. "Ready with limits" names each limit and who accepted it.
- **Missing:** each criterion not met, with the document, decision or access it needs and its owner.
- **Loose ends:** proposed ADRs, open DEC- items and assumptions that do not block the start but must close before a later point; say which point.
- **Recommendation:** what to do next, such as start with the limits, close a named decision first, or write only the sections the milestone needs.

List what you checked. A "yes" without the checks is not an answer. Record the answer in the milestone's readiness field. `intake` applies the same vocabulary to one ticket; plan applies it to a milestone.

## Break a milestone down

Break the milestone into vertical slices, each crossing the layers it needs so it can be built, tested and shown on its own. Break each slice into tickets one person or agent can finish and verify. Write each ticket in the [work-order](../system/references/ports/README.md#work-order) shape the project plan and [issue](../artifacts/references/types/issue.md) references describe: goal, sources (SRS IDs, design description sections, screens), acceptance, dependencies, risk tier and the paths it will probably touch. A ticket that cannot cite its sources is not ready; return the gap instead of inventing the source. The touched paths are a starting write set that implementation refines.

Order tickets by dependency, with uncertain or constraining work early. Tickets whose touched paths overlap are not independent: order them, move the shared change into an enabling ticket, or name an owner for the shared file. End the breakdown with a short parallel plan: the critical path, the first ready batch with shared contract tickets first, the owner of each hotspot, and a note when sequential work is cheaper. When several people or agents will build the milestone at the same time, read [parallel breakdown](references/parallel-breakdown.md).

Record the breakdown in the project plan's work breakdown section, with a tracker link for each filed ticket or the reason it is not yet filed. Filing tickets in a tracker needs authority. Preparation inside one ticket belongs to `implement`, through [implementation preparation](../system/references/implementation-preparation.md).

## Everyday planning work

| Need | Read |
| --- | --- |
| Order a backlog or choose between candidate work | [Backlog and prioritization](references/backlog-and-prioritization.md) |
| Size work, or reduce uncertainty before sizing it | [Estimates and spikes](references/estimates-and-spikes.md) |
| Report progress to stakeholders | [Status updates](references/status-updates.md) |

## Record and hand off

Resolve the home with [artifact homes](../artifacts/references/homes.md) before writing, and use [coordination storage](../artifacts/references/storage/coordination.md) for persistence. If the home map is missing or ambiguous, say so rather than choosing a path. For a single change being carried forward, record the outcome, scope and next decision in its ECR.

Stop at the requested planning result. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the plan and where it lives, and ask whether to continue to the next activity or change the plan. The next activity is `analyze` when a ticket or milestone needs requirements, `design` when consequential choices are open, `implement` when a ticket is ready, or the product owner when the question is a priority.

## Composition

- **Stack.** For estimates, spikes and sequencing that depend on the affected technology, use installed stack expertise when it is available.
- **Discipline.** For domain depth that changes the size or order of the work, use installed discipline expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
