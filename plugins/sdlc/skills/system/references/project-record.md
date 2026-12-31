# The project record: where a project stands

A project has one project record: the [work record](work-record.md) of the epic that covers the whole product. A person or an agent opens it to see where the project is and what comes next, in the same place and format in every project. [`intake`](../../intake/SKILL.md) opens it for a new product, and [`whereami`](../../whereami/SKILL.md) for a project already under way. Read all of this page before writing one.

1. **Put it in its one place.** One record covers everything the nearest `.conditor.md` covers, with a row for each system.
   - **With a tracker:** the epic that covers the whole product. Ask before creating it or editing an existing one, and keep the text it already has below the template.
   - **Without one, or when you cannot write to it:** `project.md` in the folder the `work records:` line names, `docs/issues/` by default. An epic that already has a file keeps it. Link the tracker's epic when there is one.
2. **Point to it.** Add the line `project record: <path or link>` to the `.conditor.md` that covers the project, so every session finds it and knows which copy counts. When there is no `.conditor.md`, do not create one.
3. **Copy the template,** every heading and column in this order. Write `None` under a heading with nothing to report.
4. **Start each state cell with one of these words,** for the milestone in focus:

   | State | Meaning |
   | --- | --- |
   | Settled | The user accepted it, so its document's status is `accepted`, even when a later step will add to it; for build and tests, built, tested and reviewed |
   | Draft | In progress, or written and not accepted |
   | Outdated | It is wrong and needs a change. When the user says the design is right and the code is not, the design is Settled and the code is Outdated |
   | Missing | Not started, and the next steps need it |
   | Not due | Not started, and nothing needs it yet |

5. **Number the milestone in focus** as the plan does: a project working on phase 2 writes `M2: analyze`. Before a plan exists, write `M1`. When systems are at different milestones, add each one's after its name, such as `API, M3`; the route line follows the one in focus.

```markdown
# <Project>

Route: epic — intake ✓ → define ✓ → plan ✓ → M<n>: analyze ▸ → M<n>: design → M<n>: plan → intake (tickets)

Profile: <components and their software types; areas; stack>

## Position

Each step updates its own cells, the corrections it closes, and Now and Next when it stops. `whereami` rechecks everything. Each cell starts with Settled, Draft, Outdated, Missing or Not due.

- **Now:** <the milestone in focus and what is happening in it>
- **Next:** <the one next step, in plain words>
- **Last full check:** <date>
- **Scope and plan:** <state>: <links>

| System | Requirements | Design | Build and tests | Release and operation |
| --- | --- | --- | --- | --- |
| <name> (`<folder or repository>`) | <state>: <link> | <state>: <link> | <state>: <link or reason> | <state> |

### Decisions not yet in a document

| Decision | Belongs in |
| --- | --- |

### Corrections

| Correction | When | Handled in | Status |
| --- | --- | --- | --- |

### Not checked

## Expertise by step

- <step, such as M1: analyze>:
```

- **Decisions** leave the table when the document they belong in holds them.
- **Corrections** have a time of `Now`, `Before <milestone or release>` or `Leave it`, and a status of `Open`, `Done` or `Accepted as is`. `Handled in` names the step or links the work item that makes the correction.

## Keeping it current

A step that changes what the record says updates it when it stops, including a bug or feature that has its own work record. The record links documents and work items and does not repeat them.

| When | Update |
| --- | --- |
| Any step stops | The route line, Now and Next, when the step is on the project's own route; decisions it wrote into a document; corrections it closed |
| `define` or `plan` is accepted | Scope and plan |
| `analyze` or `design` is accepted | Its cell |
| `review` finishes, or [`deliver`](../../deliver/SKILL.md) finishes a milestone | Build and tests. While tickets run in parallel, only the session that coordinates them writes here |
| `release` finishes, or the user decides not to release the milestone | Release and operation, naming what is live, such as `Settled: M1 live`. Then move to the next milestone: `M2: analyze ▸`, with the other cells reset for it. After the last one, end the route with `— closed` |

A `whereami` run rechecks every line against the documents and the code. It keeps each decision still in no document and each correction that is open or `Accepted as is`.
