---
name: prototype
description: >-
  Builds a clickable prototype from journeys and screen specs on a design system built first, or a
  throwaway probe of one rule or layout. Use for interactive or hand-off prototypes and quick tries.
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

[Design](../design/SKILL.md) owns the decisions: what the product does, which options are credible and what counts as evidence. This method owns building what shows or tests them. The [prototype contract](../artifacts/references/types/prototype.md) defines the evidence a frontend needs and the record that goes with it; this method does not redefine it.

Within the lifecycle, the method runs inside the `design` step, after `intake` has stated the route. It is a method that step uses, not a step of its own: the design step's expertise search, work record line and stop cover it. A request for a prototype that arrives as new work starts at `intake` like any other.

## Choose the shape

| The request | Shape | Read |
| --- | --- | --- |
| Show the whole product, or a set of journeys, screen by screen in every state, for review, sign-off or hand-off | **Specified prototype** | [Specified prototype](references/specified-prototype.md), then [prototype foundations](references/prototype-foundations.md) |
| Check whether a rule, state model or data shape holds up before it is built | **Logic probe** | [Probes](references/probes.md) |
| Compare a few layouts of one existing page inside the running application | **Layout probe** | [Probes](references/probes.md) |

Most requests for "a prototype" of a product, a design system with pages, or "turn these specs into something clickable" are specified prototypes, and a milestone's validation evidence is one. Words like "quick", "try", "throwaway" or "before we decide" about one rule or one page point to a probe. When unsure and the user is available, ask which they want; otherwise state the assumption at the top of the work.

## A specified prototype

Its quality comes from the order of work, and each step depends on the one before:

1. **Inputs before markup.** Journeys or a PRD are required; without them, stop and ask. Screen specifications and data shapes are `design`'s documents: when they are missing or thin, the design step writes them in the design specification and the API specification or data model before anything is built. A made-up data canon and design principles are drafted for review when missing, and a missing visual direction is settled by proposing distinct directions. Nothing is built from a draft the user has not accepted.
2. **The shared design system before any page.** One owner builds tokens, every component in every state, icons, mock data in the data shapes' exact form and a catalogue page. You inspect its screenshots before pages start.
3. **Pages in parallel, each with owned files.** Builders compose from the system and the mock data. They never invent copy, data or states, and never restyle a component; gaps go back to the system owner.
4. **Screenshot critique, then a fresh review.** Each page is captured in every state, in light, dark and narrow widths, inspected and repaired over several rounds. Fresh reviewers then report ranked findings with an owner.
5. **Every later change in the design system first.** Review feedback, a new screen or a visual defect changes the shared system first; pages then adopt it and drop their local version. The drift check in [specified prototype](references/specified-prototype.md#make-every-change-in-the-design-system-first) catches pages that bypass it.
6. **Feedback becomes numbered principles** that bind every later page.

The prototype's subjects belong in the design step's [expertise search](../system/references/composition.md#search-expertise-per-section): interface and visual design, accessibility, the copy the specifications leave open, and the browser runner that takes the screenshots. A builder or reviewer working in its own context runs the same search there and names what it loaded in its return. Without matching expertise, follow the project's design evidence and primary sources; the order above still holds.

## A probe

A probe is disposable code that answers one question framed by design, then is deleted. Build the smallest runnable thing that shows the answer: realistic content, the states the question reaches, and the full relevant state visible after every action. No persistence, tests or polish. Record the question, what was observed, the verdict and what would reverse it where the decision lives; then delete the probe or park it on a throwaway branch. Do not extend it to a second question or promote its code.

## Stop

A specified prototype stops when the user has the entry page and its record, every specified state renders, the review round's findings are resolved or listed, and what remains unverified is stated. A probe stops when its question has an answer, or when its limit is explicit.

Then return to the design step, which [asks the user to check the work](../system/references/transitions.md#ask-the-user-to-check-the-work): the prototype to click through and its record, each open decision as options with a recommendation, and specific questions. The prototype becomes `accepted` only on the user's answer; feedback revises it, through the design system first, and it is shown again.

## Anti-patterns

- building pages before the design system exists, or fixing a look inside one page "because it was quicker";
- inventing a product, copy, data or states to fill a missing input;
- drafting screen specifications or data shapes inside the prototype instead of in the design documents;
- reporting a page as done without the screenshots that were reviewed;
- calling a prototype or a probe evidence of implemented behavior;
- a probe that hides its state or its active variant, or that stays in the main line.

## Composition

- **Discipline.** For interface design, visual craft, rendered checks, component and token audits and UX copy, use installed interface design and UX writing expertise when they are available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
