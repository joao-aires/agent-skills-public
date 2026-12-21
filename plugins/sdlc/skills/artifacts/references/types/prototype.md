# Prototype: the key journeys a user can click through before they are built

A prototype is the validation evidence for a frontend component: a clickable model of the key journeys, with realistic content and the states a user would judge, that the user tries before implementation starts. It is not the first implementation and not the design specification. The [design specification](design-spec.md) records the accepted interface; the prototype lets the user judge it and links back to the screens it exercises.

| Field | Value |
| --- | --- |
| Set | Validation evidence for a frontend component |
| Standard | None formal; a first slice (the design system the screens share and the key journeys of the accepted scope), with WCAG 2.2 as the accessibility reference where applicable |
| Answers | Can the user complete the key journeys, and does the interface look and behave the way they expect, before it is built? |
| Absorbs | Clickable flows, representative screens and states, realistic content, the questions put to the user and their answers |
| Default home | `prototypes/<milestone>/` in the application repository, linked from the design specification; see [artifact homes](../homes.md) for the alternate |
| Status | draft, proposed, accepted, superseded |
| Written by | `design`, before `plan` calls the milestone ready; the [prototype](../../../prototype/SKILL.md) method owns how it is built |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

The user, and later the implementer, must be able to answer:

1. Which journeys does the prototype cover, and which does it leave out?
2. How do I open it and walk each journey?
3. What does each screen show at its empty, loading, error, denied and success states?
4. Which questions am I being asked to judge, and what did I answer?
5. What changed after my feedback, and is this revision accepted?

## Contract

```markdown
# <Product or milestone> prototype

## Journeys covered
Each key journey from the design specification within the accepted scope, with
its entry and exit, and the journeys deliberately left out.

## How to run it
Link or command, revision, viewport and any test account or seed data.

## Screens and states
The screens each journey passes through and the states shown: empty, loading,
error, denied, partial, long content and success.

## Questions for the user
The specific choices the user is asked to judge, each with the options shown.

## Feedback and revisions
What the user said, what changed in response, the numbered principle each point
became in the prototype's principles file, and the revision shown again.

## Limits
What the prototype fakes or omits, and what it does not prove.

## Sources
One row per section: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

## Write it well

**The accepted scope, no more.** Draw the journeys and screens that the accepted requirements and the request cover. A screen for a feature the product does not have or the scope does not include, such as a later milestone's dashboard, appears only when the user asked for exploration: kept apart from the journeys to judge and labelled as out-of-scope exploration. Concept screens mixed into the journeys turn a design review into a scope discussion.

**A first slice, at the fidelity the question needs.** The evidence a milestone needs is a first slice: the design system its screens share, built first, and the key journeys of the accepted scope, clickable in the states they reach. Further screens follow on request. Within the slice, use the lowest fidelity that lets the user judge the open choice. Navigation and task order need clickable wireframes. Visual direction, density and typography need rendered screens. Interaction timing and feedback need a working prototype. Say which parts are which.

**Real content and states.** Use realistic data, the longest and shortest plausible values and the failure states. A happy path alone hides most of what users reject.

**Ask, do not present.** End each walkthrough with specific questions, for example "Should saving a search confirm in place or open the list?", rather than "Any feedback?". Record each answer and the change it caused, and [turn each point into a principle](../../../prototype/references/specified-prototype.md#turn-feedback-into-principles) that binds the screens not yet shown.

**Keep it disposable.** A prototype answers questions; it is not the code implementation keeps. Implementation builds from the accepted design specification and checks its screens against the accepted prototype.

**Common failures:**

- concept screens for features outside the accepted scope, unlabelled;
- a static picture presented as a clickable journey;
- placeholder text that hides length, hierarchy or validation problems;
- only the happy path;
- feedback recorded but the prototype never shown again;
- a prototype treated as accepted because nobody objected.

## Readiness checks

| Check | Question |
| --- | --- |
| Coverage | Does every key journey in the design specification have a clickable path? |
| Scope | Does every screen belong to the accepted scope, with any exploration labelled out of scope? |
| States | Are the empty, loading, error, denied and success states shown where they occur? |
| Content | Is the content realistic, including long values and error messages? |
| Questions | Were specific questions asked, and are the answers recorded? |
| Revision | Was the revised prototype shown again after feedback? |
| Acceptance | Did the user accept this revision, in their own words? |

## Handoff

`plan` needs the accepted revision before calling the milestone ready. Implementation needs the link and revision to build against, and `test` compares the running screens with it. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Saved searches prototype

## Journeys covered
Save a search from results; reopen it from the list; delete it. Out: sharing.

## How to run it
https://design.example.com/proto/saved-searches@v3 — desktop 1280px and mobile 390px.

## Screens and states
Results → save dialog (empty name, duplicate name, saved) → list (empty, 1, 40 items) → delete confirm.

## Questions for the user
1. Confirm in place or open the list after saving? Options A and B are both clickable.
2. Is 40 items without search usable, or does the list need a filter?

## Feedback and revisions
v2: user chose A and asked for a filter above 20 items; principle 4 now says any list over
20 items offers a filter. v3 adds the filter. Accepted on v3.

## Limits
No real persistence; delete always succeeds.

## Sources
| Section | Source |
| --- | --- |
| Journeys covered | Design specification §Flow and screens |
| Screens and states | WCAG 2.2 for focus and contrast; design specification §Screens |
| Questions for the user | Not applicable; the questions come from the open decisions |
```
