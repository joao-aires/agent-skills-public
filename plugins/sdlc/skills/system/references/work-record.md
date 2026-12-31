# The work record: where the work is

Every routed piece of work keeps its state in one work record. This reference covers what that record is, the `Route:` and `Profile:` lines and their syntax, the `## Expertise by step` section, and the engagement state for work with several threads: focus, parallel threads, reopens and side topics. Read it when you open, read or update a work record, or when the work stops being a straight line.

## What the work record is

Every piece of work that `intake` routes has one **work record**: the work item itself, which holds where the work is. The [routes table](work-types.md#routes) names it for each type: the ECR for a feature or improvement, the incident record for an incident, and an issue for everything else: an epic, a bug, a chore, a spike, a hotfix and each ticket that [`deliver`](../../deliver/SKILL.md) runs. The documents the steps write, such as the PRD, the project plan or a research report, are linked from it and stay with the activities that own them.

It is not an extra document. It is the work item the work has anyway, created in its [home](../../artifacts/references/homes.md) by the route's first step before any other work: `intake`, or `fix` for a hotfix and `run-incident-response` for an incident, which start without it. Every type has a file home in the repository when no tracker or workspace is configured, so the state never lives only in the conversation.

The epic that covers a whole product has a fixed place and format, so anyone can see where the project stands: the [project record](project-record.md).

## The route line

The work's state is one line, directly under the record's title:

```text
Route: feature — intake ✓ → analyze ✓ → design ▸ proposed → implement → test → review → release
```

- `✓` marks a step done; `(with limits: …)` after it names what was not verified.
- `▸` marks the current step. After it, `proposed` means a [`check` step](transitions.md#how-each-step-stops) has shown its output and waits for the user's answer, and `blocked: …` names what it waits on.
- A light check made inside another step reads `(checked)`, such as `analyze (checked)`. Steps repeated for each milestone carry its name, such as `M1: analyze ✓`.
- The steps and depths are copied from the work type's route. `intake` does not lighten a full step on its own judgment: work that looks smaller than its type is reclassified, out loud, to the type that fits.
- A route that hands its results back to `intake`, such as a spike's new work items or an incident's follow-ups, ends with `→ intake`. That step is the next one: the results enter there, never straight into `implement` or `fix`.
- A route whose last step is done ends with `— closed`.

## The profile and the expertise by step

Under the route line, a `Profile:` line states what the work is about, in plain words: the components and their software types, the areas it touches and the stack, such as `Profile: browser page (frontend); interface; TypeScript, tsc`. `intake` writes it from the request and the repository, and any step corrects it when the work shows more. It records facts about the work, not skills: each step builds its [expertise search](composition.md#search-expertise-per-section) from it.

The step that opens the record also writes `## Expertise by step` with one empty line per later step that writes code or a document, `- design:`, and each step fills its own line with what its search found and loaded. [Composition](composition.md#search-expertise-per-section) owns the line's format and what an empty line means.

## Reading and updating it

Each step reads the lines before its work and updates the route line at its stop, together with the sections of the record it owns. A new session reads the work record first and resumes from it. When the project has a [project record](project-record.md), which `.conditor.md` names, the step also [updates its part of it](project-record.md#keeping-it-current) at the same stop.

The phase is not written: it follows from the current activity. A tracker status, the pull request and the conversation show this state and do not replace it; when they disagree, the work record is right and the others are updated. For an epic, the epic's issue carries the line with the milestone in focus, and the project plan keeps the milestone status and ticket index.

## When the work needs an engagement state

Real work does not move through phases in a straight line. A person may design a UI, implement part of it, return to design when the implementation reveals a missing state, and keep a backend contract and a data question open at the same time. The lifecycle is a graph, not a pipeline.

The engagement state is a small record of what is actually happening, kept in the work record under the route line. It keeps the agent from losing the plot without turning the lifecycle into a gate ceremony. Use it when:

- the work spans several activities or sessions;
- the user moves back and forth between design and implementation;
- requirements and design, or two software types, are active together;
- a side topic could silently change the design;
- implementation starts before the design is settled;
- another agent or person may pick up the work.

Do not use it for a one-shot question or a small fix: the route line is enough there. For project-level work, such as a new product writing its standing documents milestone by milestone, the work record is the epic's issue. A new session resumes from the state's focus and keeps it current at each transition. A project record's Now and Next are its focus and next transition: keep only the threads, parked topics and authority in the state block.

```markdown
## Engagement state

Focus: <the thread receiving attention now>

Threads:
- <activity> — <software type> — <stopping point> — <status>
- <activity> — <software type> — <stopping point> — <status>

Decisions:
- <accepted decision>
- <open decision and owner>

Parked:
- <aside> — return after <condition>

Next transition:
- <what must be decided or produced before the focus changes>

Authority:
- <what the work may currently read, write, publish or implement>
```

For a short engagement, compress it:

```text
Focus: frontend saved-searches design. Backend contract accepted; AI not affected.
```

### Rules

1. **One focus, many threads.** Attend to one thread at a time, but do not pretend the others are finished.
2. **Switching is explicit.** Say what you are switching to and why.
3. **Returning is a reopen, not a reset.** Check what evidence changed and which dependent decisions must be revisited; see [reopens](#reopen-an-earlier-decision).
4. **Parallel phases are allowed.** Requirements and design, or frontend and backend design, can be active together. Each thread has its own stopping point and artifact.
5. **Transitions are announcements, not gates.** "Moving from design to implementation preparation" is a state change. It needs the user's answer when [asking before moving on](transitions.md#ask-before-moving-on), and no other ceremony.
6. **An epic plans in waves.** For an epic, the state block in the epic's issue names the milestone in focus and where it is in its loop (`analyze`, `design`, then `plan` for readiness and tickets); each ticket cut from it becomes its own thread through `intake`. While [`deliver`](../../deliver/SKILL.md) runs the tickets, the focus names the milestone, the step and what it waits on, such as "delivering M1, step 3, waiting on T7"; ticket status stays in the tracker.
7. **Side topics are classified** before they are followed; see [side topics](#side-topics).
8. **Static labels are not runtime state.** A skill's `phase` metadata says where it primarily belongs; the engagement state says what is happening now.
9. **One thread does not silently change another.** If a frontend decision changes the API contract, reopen the backend or seam thread explicitly.

### Threads

A thread is one line of work with its own id, current phase, stopping point and evidence. It moves through phases; it is not a phase and not a session. A thread carries a software type only when the type changes the evidence; [software types](../../artifacts/references/software-types.md) says what evidence each type needs.

```markdown
Threads:
- T1 Saved searches — backend — implementation — running
- T2 Export panel — frontend — testing — waiting on T1
- T3 Seam: error and pagination — shared — design — open
```

When a thread is delegated, its line carries the phase and the active delegate, and the coordinator records each work order as a [claim record](ports/README.md#claim-record), updated on dispatch and on return:

```markdown
Threads:
- T1 Saved searches — implementation — impl delegate — running
- T2 Export panel — testing — test delegate — waiting on T1
```

[Delegation](delegation.md#when-to-delegate) owns how work splits into delegates by thread and phase.

### Announce a transition

When work is interleaved, handed off or resumed, state the transition:

```text
Current: design
Next: implementation preparation
Carried forward: accepted design X, requirements Y, evidence Z
Open: decision A, owner B
Parked: aside C, return point D
Authority: implementation is / is not authorized
```

A single bounded task does not need it.

### Keep it small

- Do not create a state block for a small fix; the route line is enough.
- Do not require every thread to have a software type.
- Do not use the state block as an approval gate.
- Do not repeat accepted decisions in every thread; link the authority.
- Do not turn a parked aside into a backlog item unless the user wants it tracked.

The state block is a reading aid. If it is longer than the work it describes, cut it.

## Reopen an earlier decision

A phase can reopen an earlier decision when new evidence invalidates its premise. Returning to an earlier activity is a **reopen**, not a reset; do not keep implementing on a contradicted design.

1. Name the decision or premise that changed and the evidence that changed it.
2. Reopen the owning thread and update its artifact; do not rewrite history silently.
3. Identify dependent decisions, artifacts and implementation slices.
4. Update or mark them superseded, and recheck the seam.
5. State what implementation, if any, must pause or be revised.
6. Record the new decision owner and the next evidence needed.

A reopen is not a full restart. Keep accepted decisions that the new evidence does not touch.

## Side topics

Classify an interruption before following it:

| Kind | Response |
| --- | --- |
| In-scope aside | Answer briefly and return to the current focus |
| Blocking decision | Pause only dependent work; record the owner |
| New activity | State the activity, its stopping point and whether it replaces or follows the current work |
| New piece of work | Start it at `intake`, even in the same session as `setup` or a finished activity; state its route before any code |
| Out of scope | Record it as parked or deferred; do not expand scope silently |

Do not let an aside silently change the phase. If it changes a design premise, say so and reopen design explicitly.
