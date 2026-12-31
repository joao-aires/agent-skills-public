# Transitions: how a step starts and stops

This reference covers the lifecycle of one step on a route: how it starts, what its At a glance block promises, how it stops and how it asks before moving on. Read it when a step begins or ends. The [work record](work-record.md) holds where the work is, and [handoff](handoff.md) says what the next phase needs.

## Follow the stated route

Once `intake` has stated a route, the route is the plan for that piece of work. Each step runs by loading the skill of the activity that owns it, doing what its [At a glance](#at-a-glance-each-activitys-entry-and-exit) block says first, and following it to its stopping point. A [light check](work-types.md#mode-build-or-change-a-baseline) is the exception: the step before it makes the check at its own stop, without loading the light step's activity. When a step ends, the next step is the one the route names, not whichever skill looks closest.

- **The route is written down.** `intake` writes it as the route line of the [work record](work-record.md), and each step reads it first and updates it at its stop. A step that is not the current one is a change of route. A route that has reached its last step is closed, and new work starts again at `intake`.
- **An activity is a skill to load, not a verb.** Activity names such as `test`, `review` or `release` are also everyday words. Running the test suite is not the `test` step, and reading the diff is not the `review` step: the step happens when its skill is loaded and followed. Skills therefore name the next step as "the `test` skill", and an activity only the user can start as a command to suggest, such as `/release`.
- **Where a step runs does not change which skill it uses.** A step may run in a delegate or, when the host has no separate context, inline in the current one. Either way its skill is loaded first and its method followed; inline only changes the independence recorded with the result.
- **A standing document changes in the activity that writes it.** The PRD changes in `define`, the SRS in `analyze`, the SDD, design specification, API specification and ADRs in `design`, the project plan in `plan` and the test plan in `test`; each type reference's `Written by` row names its writer. Editing one by hand from another activity skips that activity's impact analysis, expertise search and stop. The status lines `deliver` keeps in the project plan are bookkeeping, not content.
- **Skipping a step is a change of route, said out loud.** When a step looks unnecessary, name it, say why and ask, or send the request back to `intake` to reclassify. Do not skip it silently.
- **Expertise serves a step; it does not replace one.** A design, framework or writing skill loads inside the activity's [expertise search](composition.md#search-expertise-per-section). Loading it first and working from it, with no route stated, skips the route.

## At a glance: each activity's entry and exit

Every activity opens with an `## At a glance` block, right after its first paragraph, so the agent sees where the step starts and ends before reading the rest:

```markdown
## At a glance

- **First:** the step to take before any other work, usually the expertise search with this activity's subjects, whose result fills the step's line under `## Expertise by step` in the work record.
- **Produces:** the documents, sections or work products it writes, and where they live.
- **Stops at:** the result it ends on, and what it does not do.
- **Next:** the skill each route continues with after it, written as "the `name` skill" or, for an activity only the user starts, as a command to suggest; and where the route ends.
```

The block is the activity's contract; its body explains how. The **Next** item names every activity that follows it on a [work-type route](work-types.md#routes), skipping light checks, and the **Stops at** item matches the activity's [stop kind](#how-each-step-stops). `python scripts/validate_plugins.py` checks both against [`work-types.json`](work-types.json).

Each document the step wrote ends with its `## Sources`: what each section rests on. The activity's `## Stopping point` section, the last before `## Composition`, says what to show and what to ask when it stops. A return reports the stop with a [stage outcome](ports/README.md#stage-outcome): accepted, verified or implemented is `done`; limited or ready with limits is `done-with-limits`; blocked is `blocked`. None of them silently merges, deploys or publishes.

## Ask before moving on

When an activity finishes its job, it:

1. presents what it wrote and where: the artifact, section or revision, with links or paths, its line under `## Expertise by step`, and the [project record](project-record.md#keeping-it-current) updated when the project has one;
2. names the next activity that fits the result, and why;
3. asks the user whether to continue to that activity or change something in what was just done.

When the next activity is one only the user can start, an activity marked explicit-only in its metadata such as `release`, suggest the command instead, for example "Run `/release` when you want to release M1". Continue only on the user's answer. A suggestion is not the question, and an available skill is not consent. A change request reopens the work just finished. In an unattended run with no one to ask, return the result and the proposed next activity without starting it.

### When the question tool is unavailable

Use the client's question tool when it has one. When the tool is missing, fails or comes back cancelled (some clients cancel it in non-interactive runs), ask the same question in plain text at the end of the reply, with the options and your recommendation, and stop there. A cancelled question is not an answer: do not take the recommended option, choose for the user or continue into work that depends on the answer.

### Ask the user to check the work

After `define`, `analyze` and `design`, the stop is where the user checks the work, so it must give them something to judge:

- **Show it.** The documents or sections written, with paths or links, each ending with its `## Sources`, and for `design` the [validation evidence](../../artifacts/references/software-types.md#validation-evidence) for each type, such as the prototype to click through.
- **Put decisions as options.** Each open decision with its options, their trade-offs and a recommendation.
- **Ask specific questions.** "Should a viewer be able to export, or only the owner?" lets the user answer; "Any feedback?" does not.
- **Accept on the answer.** A document becomes `accepted` only on the user's answer. Silence, an unattended run or the agent's own review leaves it `proposed`.
- **Revise and show again.** Feedback reopens the work: revise the documents or evidence, then show the new revision with the questions that remain. Repeat until the user accepts or stops.

`plan` stops the same way as these three, with the plan as the thing to judge. Its question is whether this is the right way to execute the work. Later stops ask narrower questions: [`deliver`](../../deliver/SKILL.md) asks only for the go-ahead and model use for the first batch, and `release` names the exact action and target it asks to perform.

## How each step stops

Each route activity has one stop kind, set in [`work-types.json`](work-types.json):

- **`check`:** the user checks the work, as [above](#ask-the-user-to-check-the-work).
- **`ask`:** the step [asks before moving on](#ask-before-moving-on).
- **`continue`:** inside the implement, test and review loop, the step hands off without asking; the loop asks once the change is verified, at `review`. Not asking does not merge the steps. The next step still loads its own skill and runs in full from its own first item, including its own expertise search and its own line in the work record, even when it runs in the same turn.

<!-- BEGIN GENERATED: activity-stops -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Activity | Stop | What it does when its step ends |
| --- | --- | --- |
| `intake` | `ask` | presents its result, names the next step and asks before moving on |
| `define` | `check` | shows its output and stops; only the user's answer accepts it, and a standing go-ahead does not |
| `plan` | `check` | shows its output and stops; only the user's answer accepts it, and a standing go-ahead does not |
| `analyze` | `check` | shows its output and stops; only the user's answer accepts it, and a standing go-ahead does not |
| `design` | `check` | shows its output and stops; only the user's answer accepts it, and a standing go-ahead does not |
| `implement` | `continue` | hands off to the next step without asking, inside the implement, test and review loop; the next step still runs in full, from its own first item |
| `fix` | `continue` | hands off to the next step without asking, inside the implement, test and review loop; the next step still runs in full, from its own first item |
| `test` | `continue` | hands off to the next step without asking, inside the implement, test and review loop; the next step still runs in full, from its own first item |
| `review` | `ask` | presents its result, names the next step and asks before moving on |
| `release` | `ask` | presents its result, names the next step and asks before moving on |
| `run-incident-response` | `ask` | presents its result, names the next step and asks before moving on |
| `run-postmortem` | `ask` | presents its result, names the next step and asks before moving on |

<!-- END GENERATED: activity-stops -->

**Every stop shows what the step consulted.** The expertise a step loaded is part of what it produces, not a private preparation. Whatever its kind, a step that wrote code or a document ends by showing its [expertise list](composition.md#search-expertise-per-section): the skills it loaded and those it found but did not load, with the reason. That is its line under `## Expertise by step` in the work record, which the step that opened the record wrote empty for it. A line that says the search found nothing is a valid result; an empty line means the search was skipped. A search with nothing loaded shows up here, for the user and for any audit of the run.

**A go-ahead covers what has been shown.** "Go ahead with your recommendations" accepts the output in front of the user and the next step it names. It does not accept a later `check` stop in advance: that step still shows its output and waits, because the user cannot accept what they have not seen. Under a standing go-ahead, `ask` and `continue` steps may carry on, each still loading its own skill.

## When the request changes

When a request changes from one stopping point to another, say so and apply the new activity. For example, a design discussion that becomes "build it" is an implementation request; a bug report that becomes "why is this happening?" is an investigation. Do not silently cross the boundary. [Proportion](proportion.md) covers how deep each step goes.
