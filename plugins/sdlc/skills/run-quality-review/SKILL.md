---
name: run-quality-review
description: >-
  Activity that assesses a codebase and its running software for quality problems (architecture,
  performance, reliability, testability, UX consistency, developer experience) and stops at
  evidence-backed work items, each with a quality goal, a suggested work type and a risk tier,
  without changing code. Applies when someone asks what to improve next or to review technical
  debt, code feels hard to change, a part of the product feels slow, fragile or inconsistent,
  or a performance or resilience review is due.
user-invocable: true
disable-model-invocation: true
metadata:
  kind: activity
  domain: development
  phase: maintenance
  scope: generic
  invocation: user
---

# Run quality review

Assess the codebase and the running software for quality problems, and stop at evidence-backed work items.

Read [system](../system/SKILL.md) for scope and stopping point. The quality characteristics of ISO/IEC 25010 (performance efficiency, reliability, maintainability, usability, compatibility and portability among them) are a checklist for what to look at, not a report structure. Security and privacy weaknesses belong to [run-security-review](../run-security-review/SKILL.md).

**Signals.** A quality review processes internal quality signals: technical debt, slow or fragile areas, performance and resilience reviews. It raises improvements, and sometimes a bug when the evidence shows behavior that differs from what was intended. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

A request that already names the change and its goal, such as "make the export twice as fast", needs no review: it goes to `intake` as an improvement.

## At a glance

- **First:** name the area and the quality concern as the focus and where the work items go, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) with these subjects: the stack's profiling and testing tools, architecture, and interface design or observability where the concern calls for them. Show the list and load what applies.
- **Produces:** prioritized work items in the [issue](../artifacts/references/types/issue.md) shape: problem, evidence, quality goal, suggested work type and risk tier.
- **Stops at:** the work items, or the finding that nothing is worth changing. It changes no code and creates no tickets.
- **Next:** Load the `intake` skill for each item, usually as an improvement; the improvement route then continues with the `implement` skill.

## Find problems that matter

Use the code, its history and runtime evidence to find a problem that matters in practice. Look for changes that repeatedly touch unrelated modules, expensive operations in an important journey, failures that are hard to diagnose, inconsistent interactions, and slow or unreliable development checks. Runtime evidence includes traces, metrics, logs, incident and postmortem records, profiling and load results, and what you observe by running the application. Follow the evidence far enough to tell a cause from a disliked coding style.

Choose the lens by the concern, without imposing another process:

| Concern | Examine and use |
| --- | --- |
| Architecture | Responsibilities, dependency direction, ownership, coupling and change hotspots, seams and testability. Read the [architecture scan](references/architecture-scan.md) for hotspot-weighted scoping, the deletion test and recommendation strength; use [codebase-design](../codebase-design/SKILL.md) for the vocabulary. |
| Performance and reliability | Measured latency, throughput, resource use and failure behavior in the journeys that matter, against the targets in the [reliability](../software-architecture/references/reliability.md) reference or the SRS. Report an unmeasured target as unmeasured. |
| UX consistency | The accepted design and the running interface, with available interface-design expertise for interaction and visual critique. Prefer reusing existing design decisions for a narrow inconsistency over proposing a redesign. |
| Usability evidence | Actual observations or a requested study, with available research expertise. |
| Developer experience | Check duration and flakiness, setup steps, build and release friction, and the history of failed changes. |

More abstraction is not better in itself, and "no worthwhile problem in this area" is a valid result.

## Write each problem as a work item

For each worthwhile problem, write a work item that `intake` can classify without the review conversation:

- **Problem and who is affected.** What happens, in which part of the system, and for whom.
- **Evidence.** The paths, commits, measurements, traces or observations that show it, and what is a hypothesis.
- **Quality goal.** The characteristic to improve and the target, measurable where possible: the current value with how it was measured, and the value that would count as improved. The ECR carries it forward, and `test` measures again after the change.
- **Bounded change.** A suggested direction and the existing behavior that must be protected, without settling the design.
- **Suggested work type and risk tier.** Usually an improvement at R1; a bug when the behavior violates an accepted requirement; higher when it touches data, money or a shared contract.
- **Value and cost.** The likely benefit compared with the cost of making and maintaining the change.

Order the items by value, cost and the strength of the evidence, and keep the set short. Use the [issue](../artifacts/references/types/issue.md) shape when the items go to a tracker. Creating tickets, running experiments against live systems and changing code each need their own request.

## Stopping point

Stop at the prioritized work items, or at the finding that nothing worth changing was found, with the evidence examined and what was not checked. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the items and where they are recorded, and ask whether to take one to `intake` or change something.

## Composition

- **Stack.** For the idioms, profiling tools and failure modes of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For interaction and visual critique, usability evidence, performance testing and observability, use installed interface design, user research, testing and operations expertise when they are available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
