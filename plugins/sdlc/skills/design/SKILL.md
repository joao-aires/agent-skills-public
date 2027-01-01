---
name: design
description: >-
  Settles how something should work before code: options, trade-offs, a decision, the SDD, API
  spec, ADRs and evidence such as a prototype. Use for boundaries, contracts or UI choices.
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: design
  scope: generic
  invocation: both
---

# Design

Design settles a proposed solution before dependent implementation, and stops at a recorded decision others can judge. It does not implement.

Read [system](../system/SKILL.md) for scope and stopping point. Design produces the question, affected components, materially different options, the linked artifacts a reviewer needs, the tradeoffs and the chosen direction.

Use the [`artifacts`](../artifacts/SKILL.md) skill for the handoff and [artifact homes](../artifacts/references/homes.md) for persistence. Read [software types](../artifacts/references/software-types.md) to decide what evidence the affected components need. Use the [design proposal contract](../artifacts/references/types/design-proposal.md) for the record.

## At a glance

- **First:** name the decision as the focus and the record you will write, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) on the work record's `Profile:` line and the sections of each document and evidence you will write. An interface adds interface design and accessibility; a service adds its contracts and data; a design crossing a trust boundary adds security and privacy. Show the list and load what applies.
- **Produces:** the design sections, edited in place or new ([SDD](../artifacts/references/types/sdd.md), API specification, design specification, security and privacy design), ADRs for real decisions, and the [validation evidence](../artifacts/references/software-types.md#validation-evidence) for each type, such as a prototype. Each document ends with its `## Sources`, and the step's expertise line goes in the work record. A spike produces a research report, an ADR and work items.
- **Stops at:** the design and its evidence shown to the user with open decisions as options, accepted only on their answer. Nothing implemented.
- **Next:** Load the `plan` skill for readiness and tickets when the design serves a milestone; the `implement` skill for a feature or improvement. A spike ends here: its work items go back to the `intake` skill, and nothing is built in this session. A requirement gap goes back to the `analyze` skill.

## Reading path

| Need | Read |
| --- | --- |
| What evidence does this kind of component need? | [Software types](../artifacts/references/software-types.md) and the [documents by phase and software type](../artifacts/references/catalog.md#documents-by-phase-and-software-type) |
| Which guide applies to this artifact? | [Design specification](../artifacts/references/types/design-spec.md), [data model](../artifacts/references/types/data-model.md), [C4](../artifacts/references/types/c4-view.md), [sequence](../artifacts/references/types/sequence-view.md), [state machine](../artifacts/references/types/state-machine.md), [compatibility matrix](../artifacts/references/types/compatibility-matrix.md) |
| How to generate and compare directions | [Option set](references/option-set.md) |
| How to test the direction before building | [Design validation](references/design-validation.md) |
| Is the proposal ready to hand off? | [Design review](references/design-review.md) |
| What must the record contain? | [Design proposal contract](../artifacts/references/types/design-proposal.md) |
| Recovery or operating procedure the design establishes | [Runbook guide](../artifacts/references/types/runbook.md) |
| Architecture decisions and boundaries | [software-architecture](../software-architecture/SKILL.md) |
| Proposed versus current C4 and sequence views | [Diagram lifecycle](../artifacts/references/diagram-lifecycle.md) |
| Parallel design threads and reopens | [Engagement state](../system/references/work-record.md#when-the-work-needs-an-engagement-state) |
| Consistency across artifacts | [Artifact assurance](../artifacts/references/assurance.md) |

## Follow the route's depth

The request's [work type](../system/references/work-types.md) sets how deep design goes, and the accepted documents set the mode:

- **Build.** No accepted design covers the area, as for an epic's milestone or a spike. Write or extend the [software design description](../artifacts/references/types/sdd.md) with its C4 views, the [API specification](../artifacts/references/types/api-spec.md), [ADRs](../artifacts/references/types/adr.md) and the [security and privacy design](../artifacts/references/types/security-and-privacy.md). Add the documents and sections each affected component's software type requires, from the [documents by phase and software type](../artifacts/references/catalog.md#documents-by-phase-and-software-type) table, and produce the [validation evidence](../artifacts/references/software-types.md#validation-evidence) for each type: a prototype for a frontend, a contract probe for a backend, an evaluation set for an AI component, usage examples for a library or CLI.
- **Change.** Accepted documents cover the area. Run the impact analysis of the [change mode](../system/references/work-types.md#mode-build-or-change-a-baseline) for the design side: find which views, interfaces and decisions are added or changed, edit them in place in the same pull request as the code, and list each edit in the ECR. Create a document only for something genuinely new: an ADR for a real decision, a UI prototype, an API specification for a new service. Do not write a separate architecture diff; the Git diff is exact and the ECR summarizes it.
- **Light check.** For a bug or a ticket that `plan` cut, the route asks only for confirmation, and the step before design makes it, as [intake](../intake/SKILL.md) describes; design is not loaded. When the user asks for design on such work anyway, check the affected views and interfaces, record "no design impact" or the impact found, and stop. Real impact goes back to `intake` to reclassify the request.
- **Spike.** The question is the subject and nothing is built. End with three records, without being asked: a [research report](../artifacts/references/types/research-report.md) with the question, the sources and the findings, gathered with the [research](../research/SKILL.md) method; an [ADR](../artifacts/references/types/adr.md), proposed or accepted, that records the answer; and the work items it implies, each with a work type, for `intake`. A recommendation in the conversation alone does not end a spike, and building the answer is new work that starts at `intake`.

## Modes

Design is one activity with several modes; the [catalog](../system/references/catalog.md#design-modes) lists them: frame, explore options, represent, decide, validate, and review and hand off. Use only the modes the decision needs, and say which one you are in.

**Decide from a settled conversation.** When a discussion already reached a technical decision, record it instead of reopening it. Write down the question, the options that were actually considered, the reasons, the decision owner and the status, then check the record against the accepted requirements. Generate new options only when a consequential alternative was never compared, and say so.

## Frame the decision

Establish the question, the accepted outcome and the constraints from supplied references and repository evidence. Identify the components the change touches and their software types:

- `frontend`, `backend`, `ai` or `library-cli`;
- `assumed` or `undecided` when the work is still at the brainstorm stage;
- `not affected` with a reason for components that are out of scope.

A type is a lookup for evidence, not a gate. If the design record would be the same whichever type it is, do not classify it. If the type changes the evidence, say so.

State what exists today at a named revision, or "greenfield; no implementation exists." Distinguish the current system from the proposed target.

Read the requirement IDs from the ECR and record how the proposed design satisfies them. Resolve the design requirements (`DR-`) for any user-facing or contract surface and link the design proposal or specification that evidences the resolution. A requirement the design leaves unanswered is a visible gap, not an implicit acceptance.

## Generate and represent options

Before designing a new component, interface or dependency, apply [minimal change](../system/references/proportion.md#add-the-least-solution) to reuse, delete or simplify first; the ladder narrows the option set. For a consequential choice, produce at least three **materially different** options, each from a different lens. Read [option set](references/option-set.md) for triggers, lenses by type, artifact fidelity and anti-patterns.

Consequential means the choice affects responsibility, behavior, ownership, failure, cost, compatibility or a boundary, or is expensive to reverse. Do not turn a local fix into an option exercise.

Link the artifacts that let a reviewer judge each option at comparable fidelity:

| Type | Guide | Validation evidence |
| --- | --- | --- |
| Frontend | [Design specification](../artifacts/references/types/design-spec.md) | [Prototype](../artifacts/references/types/prototype.md) |
| Backend | [Data model](../artifacts/references/types/data-model.md), [C4](../artifacts/references/types/c4-view.md), [sequence](../artifacts/references/types/sequence-view.md), [state machine](../artifacts/references/types/state-machine.md) | [Contract probe](../artifacts/references/types/contract-probe.md) |
| AI | The evaluation plan in the [test plan](../artifacts/references/types/test-plan.md) | [Evaluation set](../artifacts/references/types/evaluation-set.md) |
| Library/CLI | [Compatibility matrix](../artifacts/references/types/compatibility-matrix.md) | [Usage examples](../artifacts/references/types/usage-examples.md) |

Read [software types](../artifacts/references/software-types.md) for the typical artifacts and evidence for each component type. A text description alone is not enough when layout, interaction, contract shape, failure behavior or model quality is the question. Link the artifacts the decision needs. The guide owns structure, notation, fidelity and common failures. Use realistic content and the states that matter: empty, loading, busy, error, denied, stale, conflict.

When the change touches more than one type, the seam is part of the option set. Decide the contract or data shape, error and denial mapping, loading/empty distinctions, pagination, authority boundaries, retry/idempotency and compatibility once. Do not let each type section invent its own seam.

## Design the affected behavior

Choose the supporting method that matches the component. Do not force one discipline onto every type.

### Frontend

Work through the main user task before polishing a screen. Determine what the user must understand, which action should be easiest to find and what feedback explains the result. Cover the important empty, busy, error, denied and stale states.

Incorporate material domain/archetype guidance and the accepted platform constraints early. Reuse the existing design system, tokens and components. Do not invent a parallel one. Find interface, writing and usability expertise for each section of the design specification with the [expertise rule](../system/references/composition.md#search-expertise-per-section).

Develop a representative part far enough to judge the direction, within the accepted scope: a screen for a feature outside it appears only as labelled exploration the user asked for, as the [prototype](../artifacts/references/types/prototype.md) reference describes. A wireframe may answer navigation. A rendered design may answer typography, density or visual identity. When the design must be shown as a clickable prototype, screen by screen in every state, or a rule or layout needs a quick throwaway test, build it with the [prototype](../prototype/SKILL.md) method. Carry the accepted layout, tokens and component behavior into the other affected surfaces.

### Backend

Start with an operation the service must support. Identify its caller, the data it may access, the checks that permit the action and the stored changes that make the result true. Decide which changes must succeed together and which work can complete later. Explain what the caller can safely infer from success, rejection or timeout.

Follow the operation through repeated requests, partial failure and concurrent changes where they matter. An API shape alone does not settle whether a retry duplicates work or whether an old client still works. Resolve those choices before organizing framework layers. When the change alters durable facts, ownership or their rules, record the logical model with [data model](../artifacts/references/types/data-model.md). Physical schema detail stays with database guidance. Use [software-architecture](../software-architecture/SKILL.md) for choices that change architectural boundaries.

### AI

Establish the task, the quality bar and the context the model may use. Decide the provider/model boundary, the tools and authority each tool has, and the output contract consumed by the UI or service. Define the evaluation set, regression bar, failure and refusal behavior, cost/latency limits and human control. A demo response is not evaluation evidence.

### Library/CLI

Define the public surface and the consumer task. Cover compatibility, dependency surface, packaging, errors and exit codes, and usage examples for the main path and one failure path. A successful local build is not proof that a clean consumer can install or invoke it.

### Architecture

Use [software-architecture](../software-architecture/SKILL.md) when the change affects boundaries, ownership, persistence, identity, integrations or quality attributes. For new applications and boundary-changing work, inspect the current C4/sequence baseline at an explicit revision and create relevant **proposed target** views in the design record or RFC. For a local change, state why the diagrams are unaffected.

## Decide and record

Use the [design proposal contract](../artifacts/references/types/design-proposal.md). For a normal change, the ECR solution-design section can hold the proposal. Use an RFC when the proposal needs its own audience or decision process, or a linked design record when the linked artifacts or review justify it.

Record:

- the affected types and what is not affected;
- the requirement IDs the design satisfies or leaves open, including resolved `DR-` items;
- the options, lenses, tradeoffs and failure behavior;
- the seam decision when several types meet;
- the recommended option, the decision owner and the status;
- the revisit trigger and the evidence still missing;
- the first implementation slice and the key assumptions.

Do not create one proposal per software type. Create one record with a section per affected type and one seam.

## Produce the evidence for each type

For a milestone, the [validation evidence](../artifacts/references/software-types.md#validation-evidence) for every component type it touches is required, not optional: `plan` does not call the milestone ready without it. Build it from the draft documents, show it to the user and revise it on their feedback until they accept it. For a frontend, build the prototype with the [prototype](../prototype/SKILL.md) method. Skipping it needs the user's explicit decision, recorded as such in the design record and carried into the milestone's readiness answer. A change that alters a journey, contract, AI behavior or public interface updates the matching evidence.

## Validate when uncertainty is material

Read [design validation](references/design-validation.md). Use the mode that matches the question: expert critique, rendered slice, [prototype](../prototype/SKILL.md), usability observation, contract probe, bench/device observation, consumer test or AI evaluation set.

Record the target, revision, environment, observed result and limits. Validation ends at validated, limited or blocked. A validated design is still proposed relative to implementation and does not authorize building beyond the design request.

## Proportionality

A small local change may need only a short explanation beside its acceptance criteria. A cross-component or expensive-to-reverse change benefits from an option set, linked artifacts, a seam decision and a recorded owner. Invoke only the design modes whose evidence the decision needs. Do not invoke every mode for every change.

If new evidence invalidates the chosen direction, [reopen](../system/references/work-record.md#reopen-an-earlier-decision) the design decision.

## Stopping point

Before handing the design to implementation, apply [design review](references/design-review.md) and [artifact assurance](../artifacts/references/assurance.md) against the accepted requirements:

- are the options real and the linked artifact sufficient;
- are error, denial, concurrency, migration and recovery paths covered;
- is the seam consistent across the type sections;
- are reuse, changed responsibilities and integration points named;
- are open decisions and owners explicit;
- does each document and evidence record end with its `## Sources`, a row per section, and is this step's line under `## Expertise by step` filled with the search you showed.

A design document without that table is not ready to hand off or to show for acceptance.

Return the accepted or proposed design, the evidence and the unknowns. Name what implementation may start and what is blocked. A design request does not silently authorize implementation or impose a design-document approval gate on trivial edits. Then [ask the user to check the work](../system/references/transitions.md#ask-the-user-to-check-the-work): show the design documents and where they live, the validation evidence for each type (the prototype to click through, the contract probe to call, the evaluation scores, the usage examples to run) and each open decision as options with a recommendation, and ask specific questions. The design and its evidence become `accepted` only on the user's answer; feedback revises them and you show them again. Then ask whether to continue with the next step named in [At a glance](#at-a-glance), and load its skill before doing its work.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For interface, API, event, data and AI design depth, use installed discipline expertise when it is available.
- **Communication.** For C4, sequence and state diagrams and for explaining the design to its readers, use installed diagramming and technical writing expertise when they are available.
- **Security and privacy.** For threat, identity and data-protection depth when the design crosses a trust boundary, use installed security and privacy expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
