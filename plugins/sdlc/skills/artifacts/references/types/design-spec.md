# UX/UI design specification: the interface implementation can build from

A UX/UI design specification describes the product's interface: the flows, screens, states, content, components, assets, accessibility and acceptance that let implementation build the result and QA verify it without guessing. It is a standing document. A change updates the sections it affects, and its ECR links them rather than copying them. It records the accepted design, not the design decision; a [design proposal](design-proposal.md) holds the options and the choice.

| Field | Value |
| --- | --- |
| Set | Standing document |
| Standard | None formal; flows, screens, states, components and accessibility, with WCAG 2.2 as the accessibility reference where applicable |
| Answers | What must the interface look like and do, in every state, for implementation to build it and QA to verify it? |
| Absorbs | Screen inventory, user flows, content and microcopy, component and token usage, responsive and accessibility behavior |
| Default home | The design workspace or the application repository's design docs, with the design tool file and revision linked |
| Status | draft, proposed, accepted, superseded |
| Written by | `design`; changes that alter the interface update the affected sections |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

An implementer or QA reviewer must be able to answer:

1. What is the user trying to do, and what is the intended flow and scope?
2. What should each screen or step look like and do?
3. What happens at empty, loading, error, denied, partial, long-content, permission and success states?
4. Which content, components, tokens and assets are required?
5. How does it adapt across viewport, platform, theme, locale and input method?
6. What is accessible and keyboard-operable, and what does assistive technology announce?
7. What motion, feedback and validation behavior is expected?
8. What is fixed, what is still open, and what must not change?
9. How will implementation and QA know the result is done?

## Contract

```markdown
# <Product or feature> — design specification

## Intent and scope
User task, outcome, affected flow and non-goals.

## Flow and screens
Screens/steps, navigation, entry and exit, links to wireframes/mockups/prototype.

## States and edge cases
Default, hover, focus, active, disabled, empty, loading, error, denied, partial,
long-content, success and recovery.

## Content and data
Real copy, labels, validation and error messages, localization stress, required data.

## Components, tokens and assets
Reused components and tokens, justified new ones, icons/images/fonts, export notes.

## Responsive, platform and theme
Breakpoints, layout changes, platform differences, theme, density, locale and input.

## Accessibility
Semantics, focus order, keyboard path, labels, contrast, announcements and reduced motion.

## Interaction and motion
Validation timing, feedback, confirmation, undo, retry, transitions and loading indicators.

## Acceptance and design QA
Observable acceptance and the design-QA checks against the implemented result.

## Open questions and revision
Unresolved decisions, owners, the tool/file revision and what may start or must wait.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

### Status

Use draft, proposed, accepted and superseded. A proposed screen is not an accepted design, and an accepted design is not implemented behavior. Keep current, proposed and archived work separate, and never present a proposal as the accepted design. Version the specification and link the exact revision used for handoff; an unversioned link can change after review.

## Write it well

**Format.** Figma, Penpot, Sketch, code, a written spec or a combination can carry the specification. The format matters less than whether the reader can act. Wireframes, mockups, prototypes, annotations, component and token mappings, assets and content all belong to it.

**The three layers.** A tool can generate much of "the what". The rules and the rationale are what most often go missing.

| Layer | What it contains | What it prevents |
| --- | --- | --- |
| The what | Screens, measurements, type, color, spacing, assets, tokens, component references, copy | Guessing the visual result |
| The rules | States, transitions, breakpoints, edge cases, validation, focus, motion, permissions, data behavior | Building only the happy path |
| The rationale | Constraints, non-negotiables, rejected options, open questions, acceptance | Re-litigating the design during implementation |

**Structure and quality:**

- Start with the user task and flow, not the first screen.
- Say which parts are wireframe, mockup, prototype or final visual. Use a wireframe for structure and hierarchy, a mockup for visual direction and a prototype for behavior; do not use one for the question another answers.
- Compare options at comparable fidelity.
- Use real content and representative data, including the longest and shortest plausible values and localization stress.
- Annotate behavior, data and permission rules and unresolved questions; do not rely on the frame alone.
- Reuse the accepted component and token system and mark any intentional departure. Do not fork the design system.
- Name layers, frames and components by meaning so an implementer can find them.
- Cover interaction behavior: validation timing, feedback, confirmation, undo, retry and recovery, plus motion where it affects comprehension or feedback.
- List assets and export requirements: icons, images, illustrations, fonts, formats and naming.
- Link the prototype and, where useful, a short screen recording of the intended path. [Prototype](../../../prototype/SKILL.md) owns how a clickable prototype is built from this specification.

**Accessibility.** Where WCAG 2.2 applies, use it as the reference for contrast, focus visibility, target size, keyboard operation and status announcements. Specify semantics, focus order, the keyboard path, labels and the reduced-motion alternative; do not leave them to implementation.

**Relationships.** The ECR's design requirements (`DR-` IDs) state the obligation and cite the section of this specification that settles it. A [design proposal](design-proposal.md) compares options and links this specification as evidence. The [software design description](sdd.md) owns the system structure behind the interface.

**Common failures:**

- polished mockups with only the happy path;
- no empty, loading, error, denied or permission states;
- missing focus, keyboard, contrast or assistive-technology behavior;
- no responsive or adaptive rules;
- no component or token mapping, or a parallel software-architecture fork;
- placeholder copy that hides hierarchy, length or validation problems;
- interaction left to "the developer will decide";
- no prototype or demonstration of the intended behavior;
- an unversioned link that changes after review;
- no acceptance criteria or design QA;
- hidden non-negotiables and rejected options that resurface during implementation.

A clean set of screens without rules and rationale is a mood board, not a design specification.

## Readiness checks

Read the specification as the implementer and as QA:

| Category | Check |
| --- | --- |
| Intent | Are the task, outcome, flow and affected users clear? |
| Screens | Is every affected screen or step present and named? |
| States | Are default, hover, focus, active, disabled, empty, loading, error, denied, partial, long-content and success shown? |
| Content | Are real copy, labels, validation, empty and error text and localization stress supplied? |
| Components | Are existing components and tokens identified, and new ones justified? |
| Responsive | Are breakpoints, layout changes, overflow, orientation and platform differences specified? |
| Accessibility | Are semantics, focus order, keyboard path, labels, contrast, announcements and reduced motion covered? |
| Motion | Are transitions, feedback, loading indicators and the reduced-motion alternative specified? |
| Assets | Are icons, images, fonts, formats, export settings and naming listed? |
| Data | Are required fields, permissions, roles, limits and failure behavior stated? |
| Platform | Are theme, density, locale, input method and platform conventions addressed? |
| QA | Are acceptance criteria and a design-QA pass against the implemented result defined? |
| Open items | Are unresolved decisions, owners, the revision and what may start or must wait explicit? |

Also: can someone build the flow without asking what happens next? Is the fidelity appropriate to the decision?

## Handoff

The implementer needs the flow, screens, states, content, components, tokens, responsive behavior, accessibility, motion, assets and acceptance criteria. QA needs the same, sufficient to verify. The handoff can be a design file, a written specification, a prototype and a short walkthrough. The reader should not need all four to start, but should know where each lives and at which revision. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Saved searches — design specification

## Intent and scope
Let a signed-in user save, reopen and delete a search without losing context.
Non-goal: sharing saved searches.

## Flow and screens
Search results → save action → saved confirmation → saved-searches list → reopen.
Wireframes: navigation and list structure. Mockups: saved-searches panel and
empty/error states. Prototype: save, duplicate-save and delete path.

## States and edge cases
Empty, loading, saving, saved, duplicate, error, denied, long label, deleted.

## Content and data
Real labels, duplicate-name message, empty-state copy and error copy supplied.

## Components, tokens and assets
Reuse the existing list, button, toast and empty-state components.
Use the accepted surface, border and text tokens; no new palette.

## Responsive, platform and theme
Narrow: full-screen panel; wide: side panel. Long labels wrap; no truncation
without an accessible full label.

## Accessibility
Focus moves to the saved item after save; delete requires confirmation;
icon-only controls have labels; status changes are announced politely.

## Interaction and motion
Panel slide-in with a reduced-motion alternative; no animation on save failure.

## Acceptance and design QA
All states implemented; keyboard and focus path verified; design QA against the
approved frames at the linked revision.

## Open questions and revision
Whether to allow renaming in this slice. Owner: product. Revision: <file link@version>.
```
