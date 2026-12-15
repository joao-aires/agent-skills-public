---
name: system
description: Shared model of how work moves in Conditor. Covers work types and their routes (epic, feature, improvement, bug, standard change, spike, emergency fix, incident) and the signals that start maintenance work, the activity catalog, stopping points, authority, composition, transitions, phase handoffs, engagement state, delegation and dispatch, the factory ports (work order, return record, evidence block, decision request, outcomes and risk tiers), run review, implementation preparation, minimal change, project fit and the greenfield foundation path for a new product. Use it to choose the activity for a request, see where it stops and what may follow, keep threads and reopens straight, start a product from an idea, or ask for help on what to do next.
user-invocable: true
metadata:
  kind: system
  domain: development
  phase: cross-phase
  scope: generic
  invocation: both
  role: task
---

# System: how work moves

An **activity** is a requested engagement with an intent, entry conditions, an output, a stopping point, an authority boundary, the artifacts it produces or consumes, the supporting methods it may use, and the evidence that shows it is complete.

The [`artifacts`](../artifacts/SKILL.md) skill owns the durable outputs. This skill owns how work moves: which activity applies, what it produces, where it stops, who may authorize what, what the next phase needs and which methods may deepen the work.

> **In one sentence:** every requested engagement is an activity with an intent, entry conditions, output, stopping point, authority, artifacts and evidence; `system` is the shared model that keeps work scoped and composable.

## Reading path

| Need | Read |
| --- | --- |
| Classify a request, find its route and depth, or turn a signal into work | [Work types](references/work-types.md) |
| Choose an activity and see its default result | [Activity catalog](references/catalog.md) |
| Understand transitions, stopping points and asking before moving on | [Transitions](references/transitions.md) |
| Know what the next phase needs at a boundary | [Phase handoff](references/handoff.md) |
| Track focus, parallel threads and re-entry | [Engagement state](references/engagement-state.md) |
| Decide whether to hand bounded work to another context | [Delegation](references/delegation.md) |
| Start a delegate, review it per task and close it | [Dispatch](references/dispatch.md) |
| Build a set of ready tickets or a milestone | [`deliver`](../deliver/SKILL.md) |
| Write or read a work order, return record, evidence block, decision request, outcome or risk tier | [Factory ports](references/ports/README.md) |
| Learn from an agent run that went wrong or stopped early, or decide what to watch when managing agents | [Run review](references/run-review.md) |
| Order implementation work and its checks | [Implementation preparation](references/implementation-preparation.md) |
| Report review findings | [Review findings](references/review-findings.md) |
| Search expertise for each section, select supporting methods and handle absent expertise | [Composition](references/composition.md) |
| Check action scope, unattended work and consequential decisions | [Authority](references/authority.md) |
| Start a new product from an idea | [Greenfield foundation path](references/greenfield.md) |
| Keep the work proportionate to the project | [Project fit](references/project-fit.md) |
| Decide how much solution to add | [Minimal change](references/minimal-change.md) |
| Record a deliberate shortcut and when to revisit it | [Deferral ledger](references/deferral-ledger.md) |
| Understand an artifact type, home or contract | [artifacts](../artifacts/SKILL.md) |
| Persist a coordination artifact | [Coordination storage](../artifacts/references/storage/coordination.md) |

## Work types

Three concepts describe any piece of work: the **activity** (what is done), the **artifact** (what is written, and where) and the **work type** (what kind of work was asked for). The work type selects the route: which activities run, at what depth, and which artifacts they create or update. The **mode** (build a baseline, or change one that accepted documents already cover) and the **risk tier** set the depth inside the route.

`intake` is the front door: it classifies every request and returns its route. Once `plan` has cut an epic's milestone into ready tickets, the [`deliver`](../deliver/SKILL.md) workflow runs each ticket's own route. Read [work types](references/work-types.md) for the eight types, their routes and depth per phase, the build, change and light-check modes, and the signals that raise maintenance work. Activities point at that reference instead of restating routes.

## Activity model

| Field | Question |
| --- | --- |
| Identity | What activity is this? |
| Intent | What outcome does the requester want? |
| Entry conditions | What must be known or decided before it starts? |
| Output | What does the requester have afterward? |
| Stopping point | Where does this activity deliberately stop? |
| Authority | What may it read, write, publish, merge or deploy? |
| Artifacts | Which artifact types does it produce or consume? |
| Supporting methods | Which disciplines may deepen the work? |
| Evidence | What shows the activity is complete? |
| Transitions | What can follow, and what must not be silently invoked? |
| Invocation | User-facing, agent-support or explicit-only? |

## Route the work

1. **Read the requested outcome**, project instructions and accepted decisions. Treat the request as the scope; do not infer a larger engagement.
2. **Choose the activity** whose stopping point matches the request. Use the [catalog](references/catalog.md). Distinguish an activity from a supporting method. A request that names no activity enters through `intake`, which returns its [route](references/work-types.md).
3. **Check entry conditions.** If a consequential decision, source or authorization is missing, resolve what can be investigated and return the precise decision or blocker. Do not start dependent work on a guess.
4. **State the stopping point.** A planning request stops at planning; a design request stops at design; an implementation request includes the code, checks and commits within the authorized flow. Do not silently invoke explicit-only activities.
5. **Search expertise for each section** the activity writes, following the [expertise rule](references/composition.md#search-expertise-per-section): the sections of its documents are the subjects, the available skills are searched by description, primary sources fill the gaps, and each document records what was consulted. Missing optional guidance does not lower the acceptance standard.
6. **Resolve artifacts and homes** with the [`artifacts`](../artifacts/SKILL.md) skill and [artifact homes](../artifacts/references/homes.md). The activity decides what is produced; the artifact system decides its type, contract, home and evidence.
7. **Stop at the requested result and ask before moving on.** Report the outcome, where it was written, actual evidence and unresolved decisions. Then ask whether to continue to the named next activity or change something, following [ask before moving on](references/transitions.md#ask-before-moving-on). Do not continue into a later activity because its skill is available. The exception is the implement, test and review loop, which runs as one unit and asks once the change is verified.

## Engagement state

The lifecycle is a graph, not a pipeline. A person may design a UI, implement part of it, return to design, and keep a backend contract and a requirements question open at the same time.

For multi-step or interleaved work, keep a short state block: current focus, active threads, accepted and open decisions, parked asides, next transition and authority. Use [engagement state](references/engagement-state.md) for the block, the reopen protocol and the side-topic rules.

- **One focus, many threads.** Do not pretend an inactive thread is finished.
- **Returning is a reopen.** Check changed evidence and dependent decisions.
- **Parallel phases are allowed.** Requirements and design, or frontend and backend design, may run together.
- **A transition is an announcement and a question, not a gate.** Ask before moving on; add no other ceremony.
- **Static `phase` metadata is not runtime state.** The skill label says where a skill belongs; the engagement state says what is happening now.

Do not use the state block for a small bounded task. A one-line note is enough.

## Help mode

When the request is for help, command discovery or “what should I do next,” use the catalog to explain the activity that matches the user's stopping point. Give one or two copyable requests using the client's supported syntax. Explain what the user will have afterward, not a compulsory sequence. Help is read-only: do not start setup, probes, tests, installs or the suggested activity.

## Boundaries

`system` does not grant permission to create issues, publish documents, send messages, merge, deploy or access providers. The requested activity, existing policy and host controls own authorization. Planning, design, review and assessment do not silently authorize implementation.

Keep everything a task creates — data, logs, build output, test artifacts — inside the project workspace, in ignored folders, never in system or shared locations. [Authority](references/authority.md#working-boundaries) owns the other working boundaries.

Explicit-only upstream workflows remain explicit. Selecting a supporting discipline does not start a full lifecycle. Read [authority](references/authority.md) for unattended execution, consequential findings and working boundaries.

Use [composition](references/composition.md) to search expertise for each section, write a skill's `## Composition` section and preserve the outcome when a specialist is absent. Use [project fit](references/project-fit.md) to scale the work to the project and the requested change. The entry point and [Git contributions](../git-contributions/SKILL.md) own authorized publishing; the artifact system owns contracts, quality and assurance.
