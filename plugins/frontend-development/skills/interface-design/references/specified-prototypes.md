# Build a clickable prototype from specifications

Read when the requested artifact is a multi-screen clickable prototype built from product journeys and screen specifications: a hand-off prototype, a design system plus its pages, or a set of specified screens turned into HTML. Do not use it for a single screen, a landing page, a component change in a running application or production code; the rest of this skill covers those.

The prototype's job is to show every specified screen, in every state, with consistent data, so that reviewers judge the design and not the gaps. Quality comes mostly from the order of work: inputs before markup, one shared system before any page, and every later change made in that system first.

## Settle the inputs before building

A prototype built without inputs invents copy, data and states, and each page invents them differently. Check these before writing any file.

| Input | Present when | If missing or thin |
| --- | --- | --- |
| Journeys or a PRD | Personas, journeys with a trigger, steps and an outcome, and the surfaces they cross | Stop and ask. The product, its users and its journeys are the user's decision, or an installed product-definition activity's. |
| Screen specifications | One per screen a journey visits: layout, the data used, every state (loading, empty, error, partial or withheld, success) with its exact copy, interactions and acceptance | Draft, then stop for review |
| Data canon | A made-up organisation, named people with roles and access, identifier patterns, a fixed "today", several storylines with exact records and quotes | Draft, then stop for review |
| Data shapes | Field names, enums, nullability, list and pagination form, and the error, withheld and partial variants, as prose, OpenAPI or types | Draft, then stop for review |
| Visual starting point | Brand tokens, an existing application or stylesheet, a named reference with what to take and avoid, or an accepted direction | Propose directions through [design discovery](design-discovery.md) |
| Design principles | A project principles file, or agreement to start from the general rules in [visual principles](visual-principles.md) | Propose a starting set |

When the project already keeps a design specification or an API specification, use it as the screen specifications or the data shapes rather than writing a parallel document.

Check consistency across the inputs: every journey step has a screen, every entity a screen uses exists in the data shapes, and every person or identifier a screen cites exists in the canon. Resolve mismatches before building.

**Drafting a missing input.** Derive drafts from the journeys and from each other: data shapes from the journeys' nouns or an existing API, then canon records in those shapes, then screen states that use canon records. Mark each draft as proposed, list its assumptions at the top, and trace each screen, field and record to the journey step that needs it. Where the journeys leave a question open, list it rather than answering it. Build nothing from a draft until the user accepts it; [design discovery](design-discovery.md) describes how to ask one focused round.

## Build the shared system first

One owner builds the shared foundation before any page: tokens, every component the screens use in every state, icons, mock data and the theme mechanism. [Prototype foundations](prototype-foundations.md) lists what it contains. Begin with a short written plan (palette with roles, type pair, shape roles, density, kind colours, the one memorable moment) and test it against [visual craft](visual-craft.md): would this plan fit any product equally well? If so, change it.

Before any page starts, render the system's own catalogue page in light, dark and narrow widths and inspect it yourself. Show the user when the direction is new rather than given by a brand. Pages depend on the system's names and fixtures; changing them while pages are being built invalidates their screenshots.

## Build pages in parallel with owned files

Give each page or journey to one builder with an explicit list of the files it may write. Two builders never own one file, and shared files (styles, components, mock data) have one owner, the system owner. When the product has several page archetypes (list, detail, settings, wizard), finish one page of the most common archetype first and give it to the others as the pattern.

Each page builder:

- reads the principles, its screen specifications, the system's conventions and the canon before writing;
- composes from the system's components and mock data, and writes page styles for layout only, using tokens;
- puts prototype controls (journey name, previous and next links, a state selector listing every specified state) outside the product frame, so the frame shows exactly what a user would see;
- reports missing components, states, fixtures or copy instead of inventing them.

When an installed workflow defines how delegated work is briefed and returned, follow it. Every brief names the goal, the quality bar, the files to read in order, the owned files and the report format, with absolute paths, because the builder has no other context.

## Critique every page from its screenshots

Each builder runs the loop in [rendered QA](rendered-qa.md) until the page meets its acceptance: capture the first view and every specified state in light, dark and narrow widths, open every image, list defects against the specification, the principles, [visual review](visual-review.md) and measured contrast, then repair and capture again. One round rarely suffices; expect several. Two further checks help a builder see its own page:

- **Three-second test.** After a quick look at the first view, write down what the page is for and what to do next, then compare that with what the specification says a user should grasp.
- **Weakest element.** Ask whether a strong product team would ship the page, name its weakest element and fix that.

A report without the paths of the screenshots it reviewed is not finished. Open two or three of them yourself before accepting it.

Then run one review round with fresh reviewers who receive the files and specifications, not the builders' conclusions. They report ranked findings per page, each with an owner: the page, the shared system, or the specification.

## Make every change in the shared system first

This holds for every change after the system exists: review feedback, a new screen, a changed product model, a visual defect. It holds for small changes, and for changes only one page needs today.

1. **Classify.** A change to how something looks or behaves (a token, component, variant, state, icon, kind or pattern) or to what data exists (a fixture or field) belongs to the system. Only page layout, specified copy and journey links are page changes. When unsure, treat it as a system change.
2. **Change the system.** The system owner makes the change, shows it in every state in the catalogue page in both modes, and records it in the system's change list with the pages that must adopt it.
3. **Inspect before pages move.** Review the new catalogue screenshots before any page adopts the change.
4. **Adopt in pages.** Page builders use the new component, state or fixture and delete the local markup or styles it replaces, rather than keeping both.
5. **Check for drift.** After page work, look for raw colour values in pages, page styles that restyle a system class, hand-written markup for something a system component renders, and data not read from the mock data. Each finding goes back to its owner; the [component and token audit](component-and-token-audits.md) describes the inspection.

A page builder who needs something new mid-build builds the rest of the page and reports the need. Batch those needs into one system change, then rerun the affected pages. A fix made in a page "because it was quicker" makes the next page differ, and the drift compounds with every round of feedback.

## Turn feedback into principles

Show the user the entry page and how to reach each state, dark mode and narrow layouts. Collect feedback in their words. Turn each point into a numbered principle in the project's principles file: the rule, the feedback that produced it, and a check someone can run. Write it generally enough to cover pages the user has not seen yet, and show the user the wording. Then classify the change as above and rerun the affected critique loops.

Two dials are often confused. A first round of feedback often says "too crowded"; the cure is levels of detail, where only what someone needs at a glance shows by default and the rest is one step away. Overcorrected, the next round says "too plain". Richness (structure drawn rather than described, recognisable logos and avatars, colour per kind of item, a sense of place in empty states, one memorable moment per surface) is a separate dial from the amount shown. Adjust them separately.

## Completion evidence

Report the entry page, the screens and states covered, the screenshots reviewed per page, the review round's findings and their resolution, the principles added, and what remains unverified, such as keyboard behaviour that screenshots cannot show. A prototype demonstrates appearance and flow on made-up data; it is not evidence of runtime behaviour, persistence or user success.
