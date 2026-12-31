# The project record: where a project stands

A project has one project record: the [work record](work-record.md) of the epic that covers the whole product. A person or an agent opens it to see where the project is and what comes next, in the same place and format in every project. [`intake`](../../intake/SKILL.md) opens it for a new product, and [`whereami`](../../whereami/SKILL.md) for a project already under way. Read all of this page before writing one.

1. **Put it in its one place.** The project's epic in the tracker. Without a tracker, `docs/issues/project.md`, or the epic's existing file when it already has one. When a `.conditor.md` in a parent folder covers several related repositories, one record in that folder covers them, with a row for each system.
2. **Point to it.** Add the line `project record: <path or link>` to the `.conditor.md` that covers the project, so every session finds it. When there is no `.conditor.md`, do not create one.
3. **Copy the template,** every heading and column in this order. Write `None` under a heading with nothing to report.
4. **Start each state cell with one of these words,** for the milestone in focus:

   | State | Meaning |
   | --- | --- |
   | Settled | The user accepted it, even when a later step will add to it; for build and tests, built, tested and reviewed |
   | Draft | In progress, or written and not accepted |
   | Outdated | The code, a settled document or a later decision contradicts it |
   | Missing | Not started, and the next steps need it |
   | Not due | Not started, and nothing needs it yet |

5. **Number the milestone in focus** as the plan does: a project working on phase 2 writes `M2: analyze`. Before a plan exists, write `M1`.

```markdown
# <Project>

Route: epic — intake ✓ → define ✓ → plan ✓ → M<n>: analyze ▸ → M<n>: design → M<n>: plan → intake (tickets)
Profile: <components and their software types; areas; stack>

## Position

Each step updates its own cells, the corrections it closes, and Now and Next when it stops. `whereami` rechecks everything.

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
```

- **Decisions** leave the table when the document they belong in holds them.
- **Corrections** have a time of `Now`, `Before <milestone>` or `Leave it`, and a status of `Open`, `Done` or `Accepted as is`. `Handled in` names the step or links the work item that makes the correction.

## Keeping it current

The step that changes a state updates the record when it stops, together with the route line: `analyze` its Requirements cell, `design` its Design cell, and `release` the last one. A feature, bug or ticket with its own work record updates the project record only when it changes a cell, a decision or a correction. While [`deliver`](../../deliver/SKILL.md) runs tickets in parallel, only the session that coordinates them writes to it. When a milestone ends, the route line and the cells move on to the next one.

The record links documents and work items and does not repeat them.
