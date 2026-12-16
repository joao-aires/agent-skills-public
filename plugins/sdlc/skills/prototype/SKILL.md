---
name: prototype
description: >-
  Method for prototyping: a clickable, multi-screen prototype of a product built from its
  journeys or PRD and screen specifications, on a shared design system built first, for review
  and hand-off; or a quick throwaway probe of one rule, state model or layout question. Applies
  when someone asks for a clickable or interactive prototype, a UI prototype for hand-off, a
  design system and screens, specs turned into HTML, or a quick way to try a rule or layout
  before deciding.
user-invocable: true
metadata:
  kind: method
  domain: design
  phase: design
  scope: generic
  invocation: both
---

# Prototype: show the specified product, or probe one question

Read [system](../system/SKILL.md) for scope and stopping point.

[Design](../design/SKILL.md) owns the decisions: what the product does, which options are credible and what counts as evidence. This method owns building the prototype that shows or tests them. A prototype demonstrates appearance and flow on made-up data; it is never evidence of implemented behavior, persistence or user success, and it stays out of the production code.

## Choose the shape

| The request | Shape | Read |
| --- | --- | --- |
| Show the whole product, or a set of journeys, screen by screen in every state, for review, sign-off or hand-off | **Specified prototype** | [Specified prototype](references/specified-prototype.md), then [prototype foundations](references/prototype-foundations.md) |
| Check whether a rule, state model or data shape holds up before it is built | **Logic probe** | [Probes](references/probes.md) |
| Compare a few layouts of one existing page inside the running application | **Layout probe** | [Probes](references/probes.md) |

Most requests for "a prototype" of a product, a design system with pages, or "turn these specs into something clickable" are specified prototypes. Words like "quick", "try", "throwaway" or "before we decide" about one rule or one page point to a probe. When unsure and the user is available, ask which they want; otherwise state the assumption at the top of the work.

## A specified prototype

Its quality comes from the order of work, and each step depends on the one before:

1. **Inputs before markup.** Journeys or a PRD are required; without them, stop and ask. Screen specifications with every state and its copy, a made-up data canon, data shapes and design principles are drafted for review when missing, and nothing is built from a draft the user has not accepted. A missing visual direction is settled by proposing distinct directions.
2. **The shared design system before any page.** One owner builds tokens, every component in every state, icons, mock data in the data shapes' exact form and a catalogue page. You inspect its screenshots before pages start.
3. **Pages in parallel, each with owned files.** Builders compose from the system and the mock data. They never invent copy, data or states, and never restyle a component; gaps go back to the system owner.
4. **Screenshot critique, then a fresh review.** Each page is captured in every state, in light, dark and narrow widths, inspected and repaired over several rounds. Fresh reviewers then report ranked findings with an owner.
5. **Every later change in the design system first.** Review feedback, a new screen or a visual defect changes the shared system first; pages then adopt it and drop their local version. The drift check in [specified prototype](references/specified-prototype.md#make-every-change-in-the-design-system-first) catches pages that bypass it.
6. **Feedback becomes numbered principles** that bind every later page.

Use the installed interface-design capability, when present, for directions, visual craft, rendered checks and component and token audits; and UX-writing capability for copy the specifications leave open. Without them, follow the project's design evidence and primary sources; the order above still holds.

Stop when the user has the entry page, every specified state renders, the review round's findings are resolved or listed, and what remains unverified is stated.

## A probe

A probe is disposable code that answers one question framed by design, then is deleted. Build the smallest runnable thing that shows the answer: realistic content, the states the question reaches, and the full relevant state visible after every action. No persistence, tests or polish. Record the question, what was observed, the verdict and what would reverse it where the decision lives; then delete the probe or park it on a throwaway branch. Do not extend it to a second question or promote its code.

## Anti-patterns

- building pages before the design system exists, or fixing a look inside one page "because it was quicker";
- inventing a product, copy, data or states to fill a missing input;
- reporting a page as done without the screenshots that were reviewed;
- calling a prototype or a probe evidence of implemented behavior;
- a probe that hides its state or its active variant, or that stays in the main line.
