---
name: improve
description: >-
  Activity that assesses codebase improvement opportunities or carries out a named improvement,
  and stops at evidence-backed proposals or the requested verified change. Applies when the
  discussion turns to architecture, performance, reliability, testability, UX consistency or
  developer experience, code feels hard to change, technical debt or a performance or resilience
  review calls for an improvement, or someone asks what to improve next.
user-invocable: true
disable-model-invocation: true
metadata:
  kind: activity
  domain: development
  phase: maintenance
  scope: generic
  invocation: user
---

# Improve

Assess codebase improvement opportunities or carry out a specified improvement objective, and stop at evidence-backed proposals or the requested verified change. Improving is perfective or adaptive maintenance, and it also starts during delivery when a weakness turns up.

Read [system](../system/SKILL.md) for scope and stopping point. Read [verification](../test/SKILL.md) for baseline and verification, [git-contributions](../git-contributions/SKILL.md) for implementation when requested.

**Signals.** Improve processes internal quality signals: technical debt, performance and resilience reviews. It raises improvements, which enter `intake` and follow the improvement route, with improve as its implementation step. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

## Assess opportunities

Use the relevant codebase and history to find a problem that matters in practice. Look for changes that repeatedly touch unrelated modules, expensive operations in an important journey, failures that are difficult to diagnose, inconsistent interactions, or slow and unreliable development checks. Follow the evidence far enough to distinguish a cause from a disliked coding style.

For an architecture request, read [architecture scan](references/architecture-scan.md) for hotspot-weighted scoping, candidate criteria and presentation. Its visual before/after report is optional and stays outside the repository unless the user asks for it. The scan stops at findings. Implementation needs its own request.

For each worthwhile opportunity, make the proposal assessable:

- Identify who is affected and what evidence shows the problem.
- Explain the bounded change and how improvement would be measured.
- State which existing behavior needs protection.
- Compare likely value with implementation and maintenance cost.

No finding or no worthwhile change is valid. A bare request returns a short prioritized set of proposals rather than rewriting unrelated areas or creating tickets automatically.

## Implement an authorized improvement

A specific requested improvement can authorize bounded implementation. Keep a bare improvement assessment read-only. Do not force another approval for routine choices already authorized.

1. Establish a baseline, diagnose the cause and define the desired outcome.
2. Make focused changes within scope. Preserve behavior through incremental refactoring and regression checks.
3. Compare results with the baseline and report the evidence.

Choose the relevant analysis without imposing another process:

| Concern | Examine and use |
| --- | --- |
| UX | Use available integrated interface-design expertise for interaction intent, visual critique and affected-surface consistency against the accepted design. Seek UX-writing expertise separately for consequential copy. Reuse existing decisions for narrow fixes rather than initiating a redesign. |
| Usability evidence | Use available research expertise for a requested study or actual observations. |
| Architecture | Examine responsibilities, dependency direction, ownership, coupling/change hotspots, seams and testability. The [architecture scan](references/architecture-scan.md) offers hotspot-weighted candidates, the deletion test and recommendation strength when an architecture assessment is requested; use [codebase-design](../codebase-design/SKILL.md) and domain modeling where useful. Neither the scan nor its optional before/after report is mandatory. |

More abstractions are not inherently better. Tracker proposals/creation and live experiments follow the task's explicit scope.

When the proposals or the change are done, [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show what you wrote or changed and where, and ask whether to continue to the next activity or change something.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For interaction and visual critique, consequential copy and usability evidence, use installed interface design, UX writing and user research expertise when they are available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
