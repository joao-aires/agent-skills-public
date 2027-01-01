# Specified prototype: a clickable prototype built from specifications

Read when the request is a multi-screen clickable prototype of a product: for review, sign-off or hand-off, a design system with its pages, or specified screens turned into something people can click through. For a quick test of one rule or one layout, read [probes](probes.md) instead.

The [prototype contract](../../artifacts/references/types/prototype.md) says what the evidence must let the user judge. This reference covers how to build it so that every specified screen shows in every state with consistent data, and reviewers judge the design rather than the gaps. Quality comes mostly from the order of work: inputs before markup, one design system before any page, and every later change made in that system first.

Keep it to plain HTML, CSS and JavaScript that opens from a local file, with no build step and no network requests, in the prototype's [home](../../artifacts/references/homes.md), outside the production code. Reviewers can then open it anywhere, and it cannot become the implementation by accident.

## Settle the inputs before building

A prototype built without inputs invents copy, data and states, and each page invents them differently. Check these before writing any file.

| Input | Present when | If missing or thin |
| --- | --- | --- |
| Journeys or a PRD | Personas, journeys with a trigger, steps and an outcome, and the surfaces they cross | **Stop and ask.** The product, its users and its journeys are the user's decision. The design step returns the gap: to [define](../../define/SKILL.md) when there is no PRD, to [analyze](../../analyze/SKILL.md) when the requirements lack the journeys. |
| Screen specifications | One per screen a journey visits: layout, the data used, every state (loading, empty, error, partial or withheld, success) with its exact copy, interactions and acceptance | **Back to design.** They are the screens of the [design specification](../../artifacts/references/types/design-spec.md), which the design step writes and the user accepts before pages are built. |
| Data shapes | Field names, enums, nullability, list and pagination form, and the error, withheld and partial variants | **Back to design.** They are the [API specification](../../artifacts/references/types/api-spec.md) or the [data model](../../artifacts/references/types/data-model.md), written in the design step. |
| Data canon | A made-up organisation, named people with roles and access, identifier patterns, a fixed "today", several storylines with exact records and quotes | Draft, then stop for review |
| Visual starting point | Brand tokens, an existing application or stylesheet, a named reference with what to take and avoid, or an accepted direction | Propose directions, then stop for a choice |
| Design principles | A project principles file, or agreement to start from a general set | Propose a starting set |

The prototype never keeps its own copy of the screen specifications or data shapes. A gap found while building goes back to the design documents, and the pages follow them once they change.

Check consistency across the inputs: every journey step has a screen, every entity a screen uses exists in the data shapes, and every person or identifier a screen cites exists in the canon. Resolve mismatches before building.

**Drafting the canon.** Build canon records in the exact form of the data shapes, so that every screen state in the specification has the records it shows. Mark the draft as proposed, list its assumptions at the top, and trace each record to the journey step and screen state that needs it. Where the journeys leave a question open, list it rather than answering it. Send the user the canon, the direction proposals and the starting principles with the open questions in one round, and build nothing from a draft until they accept it.

**Choosing a visual direction.** When none is given, propose three directions that differ in substance, each grounded in the product's users, content and density rather than in a generic software look: named colours with roles, a type pair and why, shape and density, and the one memorable moment. Interface design expertise found by the design step's search, when there is some, guides how to develop and compare them. The user picks one or combines parts; record the choice and what was rejected.

**Starting principles.** When the project has none, propose a short set the user can accept or change, for example: three levels of detail, with only what matters at a glance shown by default; one primary action per item; lists that scan, grouped under real headings with counts; no system vocabulary on user surfaces; quiet states that still say what was checked; copy taken from the specification, never improvised; one template per kind of screen, with optional features filling slots instead of adding screens; and prototype controls kept outside the product frame. Each principle gets a rule, a reason and a check.

## Build the design system first

One owner builds the shared foundation before any page: tokens, every component the screens use in every state, icons, mock data and the theme mechanism. [Prototype foundations](prototype-foundations.md) lists what it contains. Begin with a short written plan (palette with roles, type pair, shape roles, density, colour per kind of item, the one memorable moment) and ask whether it would fit any product equally well. If it would, change it.

Before any page starts, render the system's catalogue page in light, dark and narrow widths and inspect it yourself. Show the user when the direction is new rather than given by a brand. Pages depend on the system's names and fixtures; changing them while pages are being built invalidates their screenshots.

## Build pages in parallel with owned files

Give each page or journey to one builder with an explicit list of the files it may write. Two builders never own one file, and shared files (styles, components, mock data) have one owner, the system owner. When the product has several page archetypes (list, detail, settings, wizard), finish one page of the most common archetype first and give it to the others as the pattern.

Each page builder:

- reads the principles, its screen specifications, the system's conventions and the canon before writing;
- composes from the system's components and mock data, and writes page styles for layout only, using tokens;
- puts prototype controls (journey name, previous and next links, a state selector listing every specified state) outside the product frame, so the frame shows exactly what a user would see;
- reports missing components, states, fixtures or copy instead of inventing them.

Follow the [dispatch protocol](../../system/references/dispatch.md) for briefs and returns. Every brief names the goal, the quality bar, the files to read in order, the owned files, the subjects of the [expertise search](../../system/references/composition.md#search-expertise-per-section) with the skills already found, and the report format, with absolute paths, because the builder has no other context. The builder runs the search in its own context and names what it loaded in its return.

## Critique every page from its screenshots

Each builder works in rounds until the page meets its acceptance. A round: capture the first view and every specified state in light, dark and narrow widths with the project's browser runner (for example Playwright, setting the colour scheme and a theme parameter per capture so the result does not depend on the machine), open every image, list defects against the specification, the principles and measured contrast, repair, and capture again. One round rarely suffices; expect several. Interface design expertise found by the search, when there is some, guides the detail of rendered checks and visual review. Two further checks help a builder see its own page:

- **Three-second test.** After a quick look at the first view, write down what the page is for and what to do next, then compare that with what the specification says a user should grasp.
- **Weakest element.** Ask whether a strong product team would ship the page, name its weakest element and fix that.

A report without the paths of the screenshots it reviewed is not finished. Open two or three of them yourself before accepting it.

Then run one review round with fresh reviewers who receive the files and specifications, not the builders' conclusions. They report ranked findings per page, each with an owner: the page, the design system, or the specification.

## Make every change in the design system first

This holds for every change after the system exists: review feedback, a new screen, a changed product model, a visual defect. It holds for small changes, and for changes only one page needs today.

1. **Classify.** A change to how something looks or behaves (a token, component, variant, state, icon, kind or pattern) or to what data exists (a fixture or field) belongs to the system. Only page layout, specified copy and journey links are page changes. When unsure, treat it as a system change.
2. **Change the system.** The system owner makes the change, shows it in every state on the catalogue page in both modes, and records it in the system's change list with the pages that must adopt it.
3. **Inspect before pages move.** Review the new catalogue screenshots before any page adopts the change.
4. **Adopt in pages.** Page builders use the new component, state or fixture and delete the local markup or styles it replaces, rather than keeping both.
5. **Check for drift.** After each round of page work, run [`scripts/drift_check.py`](../scripts/drift_check.py) on the prototype folder. It reports colours written in pages (hex values, colour functions such as `color-mix()`, and named colours), page styles and style attributes that change how a design-system class looks, stylesheets linked from outside the design system's folder, and records written into a page instead of read from the mock data. An intended exception carries a `drift-ok: <reason>` comment inside the rule or on the line above it. Each finding goes back to its owner.

   The check reads the HTML text without rendering it, so a clean result is not proof. It does not see styles set from JavaScript, `@import` rules or colours in SVG attributes, and a font named after a colour is reported as one. A hand-built copy of a component that uses only tokens also passes: compare a page's rows, badges and chips with what the component functions render.

A page builder who needs something new mid-build builds the rest of the page and reports the need. Batch those needs into one system change, then rerun the affected pages. A fix made in a page "because it was quicker" makes the next page differ, and the drift compounds with every round of feedback.

## Turn feedback into principles

At the design step's [stop](../../system/references/transitions.md#ask-the-user-to-check-the-work), show the user the entry page, the record and how to reach each state, dark mode and narrow layouts. Collect feedback in their words. Turn each point into a numbered principle in the project's principles file: the rule, the feedback that produced it, and a check someone can run. Write it generally enough to cover pages the user has not seen yet, and show the user the wording. Then classify the change as above and rerun the affected critique loops.

Two dials are often confused. A first round of feedback often says "too crowded"; the cure is levels of detail, where only what someone needs at a glance shows by default and the rest is one step away. Overcorrected, the next round says "too plain". Richness (structure drawn rather than described, recognisable logos and avatars, colour per kind of item, a sense of place in empty states, one memorable moment per surface) is a separate dial from the amount shown. Adjust them separately.

## Cost

This is the most expensive shape on purpose: the design system is one long run, each page is several rounds of screenshot reading, and the review round reads everything again. Build the first slice the [prototype contract](../../artifacts/references/types/prototype.md#write-it-well) asks for, the design system and the key journeys of the accepted scope, and offer the remaining screens after it is accepted. Save by keeping briefs tight and capturing crops once a page is mostly right, not by skipping rounds.

## Completion evidence

Write or update the prototype's record, as the [prototype contract](../../artifacts/references/types/prototype.md) defines it, usually a `README.md` in the prototype's folder: the journeys covered, how to open it, the screens and states, the questions for the user, the feedback with the principles it produced, the limits and its `## Sources`. The record is what the user checks and what `plan` looks for.

Alongside it, report the screenshots reviewed per page, the drift check's result, the review round's findings and their resolution, and what remains unverified, such as keyboard behaviour that screenshots cannot show.
