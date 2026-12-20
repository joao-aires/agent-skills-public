# Transitions: how activities hand off

The lifecycle is a graph of outcomes, not a compulsory pipeline. A request can start at any activity and stop at its result. When several activities are carried forward, each hands off accepted decisions, artifacts and evidence to the next; the next activity checks what it received before depending on it.

A phase can also reopen an earlier decision when new evidence invalidates its premise. Update the owning artifact and recheck dependents; do not keep implementing on a contradicted design.

## Outcome graph

| From | To | Entry evidence | Output / artifact |
| --- | --- | --- | --- |
| Setup / foundations | Planning | Working context, commands, artifact home map and accepted constraints are discoverable | README, CONTRIBUTING, artifact home map, ECR workspace pointer |
| Product definition | Project planning | The PRD is accepted: outcome, scope, non-goals, first slice and milestone order | PRD |
| Project planning | Requirements | A rough milestone plan names the milestone in focus and its entry criteria | Project plan, PRD |
| Design | Project planning | The milestone's design and the validation evidence for each component type are accepted; readiness and tickets are next | SDD sections, ADRs, design spec, validation evidence, project plan |
| Requirements | Design | Actors, permissions, behavior, quality constraints and observable acceptance are sufficient | ECR requirements and acceptance, or a decision blocker |
| Requirements | Design (parallel) | A material design question can be explored while requirements settle; the open requirement is named | Parallel threads, provisional design options, open decision |
| Design | Design validation | The chosen direction still carries material uncertainty about behavior, feasibility or quality | Validation evidence, revised option or explicit limit |
| Design validation | Design | Evidence supports, limits or contradicts the direction | Updated proposal, accepted or reopened decision |
| Design | Implementation preparation | Proposed target, affected software types, seam, alternatives and consequential decisions are understood or blocked | ECR solution design or design proposal, target views, RFC/ADR when independent |
| Implementation preparation | Implementation | Dependency-ordered increments, verification, migration and rollback are covered | ECR implementation strategy, implementation-preparation reference |
| Implementation | Testing | Actual change revision, protected behavior, deviations and planned checks are known | Work products, tests, ECR implementation/verification |
| Review | Implementation | Review findings at the reviewed head, each in the [four-part shape](review-findings.md#the-four-parts) | Findings returned to the implement, test and review loop, fixed and rechecked |
| Testing | Implementation | [Test](../../test/SKILL.md) findings at the checked revision, each in the [four-part shape](review-findings.md#the-four-parts) | Findings returned to the implement, test and review loop, fixed and rechecked |
| Implementation | Design (reopen) | Implementation reveals a missing state, an invalid contract or a contradicted premise | Reopened design thread, updated seam, dependent work paused |
| Testing | Design (reopen) | Observed behavior contradicts the accepted design or an assumption | Updated design proposal, ECR, recheck of dependents |
| Testing | Deployment | Actual checked behavior, findings, coverage gaps and current-head evidence are available | ECR verification/change review, PR, release readiness |
| Deployment | Maintenance | Actual artifact, target, gates, rollout/recovery and observed state are separated | Release note, deployment record, runbook/SLO updates |
| Maintenance | Incident or improvement | A signal, user impact or review finding warrants action | Incident record, operations review, change proposal |
| Incident | Recovery and postmortem | Impact is stabilized and evidence is preserved | Recovery evidence, incident record, postmortem draft |
| Postmortem | Intake | Learning actions change a requirement, design, control or runbook; a hotfix needs its ECR backfilled | Postmortem, action register, follow-up work items, backfilled ECR |
| Design (spike) | Intake | The spike's question is answered in an ADR, proposed or accepted, resting on a research report with its sources | The research report, the ADR and the new work items it implies, always and without being asked; nothing ships |
| Maintenance / postmortem | Design (reopen) | A signal, incident or review changes an assumption or reveals a gap | Incident/postmortem, ECR update, new decision |

Signals from operation start maintenance work, and the activity that processes each signal raises a work item at `intake`; [work types](work-types.md#signals-that-start-maintenance-work) maps each signal to the work types it raises. Maintenance activities notice problems and raise work; delivery activities carry it out. `run-quality-review` and `run-security-review` stop at work items, and `fix` and `implement` make the change on the route `intake` returns. `run-dependency-maintenance` also starts during delivery when an update is due. None of them requires a full lifecycle. `review` closes implementation: it follows testing and is the gate before merge. Security, privacy and governance are **methods** that attach to the activity that owns the decision and evidence; they do not form a separate phase.

## Follow the stated route

Once `intake` has stated a route, the route is the plan for that piece of work. Each step runs by loading the skill of the activity that owns it, doing what its [At a glance](#at-a-glance-each-activitys-entry-and-exit) block says first, and following it to its stopping point. A [light check](work-types.md#mode-build-or-change-a-baseline) is the exception: the step before it makes the check at its own stop, without loading the light step's activity. When a step ends, the next step is the one the route names, not whichever skill looks closest.

- **The route is written down.** `intake` writes it as the route line of the [work record](#the-work-record), and each step reads it first and updates it at its stop. A step that is not the current one is a change of route. A route that has reached its last step is closed, and new work starts again at `intake`.
- **An activity is a skill to load, not a verb.** Activity names such as `test`, `review` or `release` are also everyday words. Running the test suite is not the `test` step, and reading the diff is not the `review` step: the step happens when its skill is loaded and followed. Skills therefore name the next step as "the `test` skill", and an activity only the user can start as a command to suggest, such as `/release`.
- **Where a step runs does not change which skill it uses.** A step may run in a delegate or, when the host has no separate context, inline in the current one. Either way its skill is loaded first and its method followed; inline only changes the independence recorded with the result.

- **A standing document changes in the activity that writes it.** The PRD changes in `define`, the SRS in `analyze`, the SDD, design specification, API specification and ADRs in `design`, the project plan in `plan` and the test plan in `test`; each type reference's `Written by` row names its writer. Editing one by hand from another activity skips that activity's impact analysis, expertise search and stop. The status lines `deliver` keeps in the project plan are bookkeeping, not content.
- **Skipping a step is a change of route, said out loud.** When a step looks unnecessary, name it, say why and ask, or send the request back to `intake` to reclassify. Do not skip it silently.
- **Expertise serves a step; it does not replace one.** A design, framework or writing skill loads inside the activity's [expertise search](composition.md#search-expertise-per-section). Loading it first and working from it, with no route stated, skips the route.

## The work record

Every piece of work that `intake` routes has one **work record**: the work item itself, which holds where the work is. The [routes table](work-types.md#routes) names it for each type: the ECR for a feature or improvement, the incident record for an incident, and an issue for everything else: an epic, a bug, a chore, a spike, a hotfix and each ticket that [`deliver`](../../deliver/SKILL.md) runs. The documents the steps write, such as the PRD, the project plan or a research report, are linked from it and stay with the activities that own them.

It is not an extra document. It is the work item the work has anyway, created in its [home](../../artifacts/references/homes.md) by the route's first step before any other work: `intake`, or `fix` for a hotfix and `run-incident-response` for an incident, which start without it. Every type has a file home in the repository when no tracker or workspace is configured, so the state never lives only in the conversation.

Its state is one line, directly under its title:

```text
Route: feature — intake ✓ → analyze ✓ → design ▸ proposed → implement → test → review → release
```

- `✓` marks a step done; `(with limits: …)` after it names what was not verified.
- `▸` marks the current step. After it, `proposed` means a [`check` step](#how-each-step-stops) has shown its output and waits for the user's answer, and `blocked: …` names what it waits on.
- A light check made inside another step reads `(checked)`, such as `analyze (checked)`. Steps repeated for each milestone carry its name, such as `M1: analyze ✓`.
- The steps and depths are copied from the work type's route. `intake` does not lighten a full step on its own judgment: work that looks smaller than its type is reclassified, out loud, to the type that fits.
- A route that hands its results back to `intake`, such as a spike's new work items or an incident's follow-ups, ends with `→ intake`. That step is the next one: the results enter there, never straight into `implement` or `fix`.
- A route whose last step is done ends with `— closed`.

Under the route line, a `Profile:` line states what the work is about, in plain words: the components and their software types, the areas it touches and the stack, such as `Profile: browser page (frontend); interface; TypeScript, tsc`. `intake` writes it from the request and the repository, and any step corrects it when the work shows more. It records facts about the work, not skills: each step builds its [expertise search](composition.md#search-expertise-per-section) from it. The step that opens the record also writes `## Expertise by step` with one empty line per later step that writes code or a document, `- design:`, and each step fills its own line with what its search found and loaded.

Each step reads the lines before its work and updates the route line at its stop, together with the sections of the record it owns. The phase is not written: it follows from the current activity. A tracker status, the pull request and the conversation show this state and do not replace it; when they disagree, the work record is right and the others are updated. For an epic, the epic's issue carries the line with the milestone in focus, and the project plan keeps the milestone status and ticket index.

## Parallel threads

Work may have more than one active thread. A thread is one activity with its own stopping point, evidence and, when it changes the evidence, a software type.

```markdown
Threads:
- Requirements and acceptance — backend — accepted
- Backend saved-searches contract — backend — current focus
- Saved-searches panel — frontend — waiting on the contract
- Seam: error and pagination — shared — open
```

Rules:

- one focus, many threads;
- switching focus is explicit;
- each thread keeps its own stopping point and artifact;
- a type is recorded only when it changes the evidence;
- a decision in one thread that changes another reopens the affected thread explicitly.

Read [software types](../../artifacts/references/software-types.md) for the type evidence and [engagement state](engagement-state.md) for the state block.

## Re-entry and reopens

Returning to an earlier activity is a **reopen**, not a reset:

1. Name the decision or premise that changed and the evidence that changed it.
2. Reopen the owning thread and update its artifact; do not rewrite history silently.
3. Identify dependent decisions, artifacts and implementation slices.
4. Update or mark them superseded, and recheck the seam.
5. State what implementation must pause or be revised.
6. Record the new decision owner and the next evidence needed.

Keep accepted decisions that the new evidence does not touch. A reopen does not require a full lifecycle restart.

## Side topics

When an interruption appears, classify it:

| Kind | Response |
| --- | --- |
| In-scope aside | Answer briefly and return to the current focus |
| Blocking decision | Pause only dependent work; record the owner |
| New activity | State the activity, its stopping point and whether it replaces or follows the current work |
| New piece of work | Start it at `intake`, even in the same session as `setup` or a finished activity; state its route before any code |
| Out of scope | Record it as parked or deferred; do not expand scope silently |

Do not let an aside silently change the phase. If it changes a design premise, say so and reopen design explicitly.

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

The expertise a step loaded is part of what it produces, not a private preparation: the step fills its own line under `## Expertise by step` in the work record, and the stop shows it. A line that says the search found nothing is a valid result; an empty line means the search was skipped. Each document the step wrote ends with its `## Sources`: what each section rests on. The activity's `## Stopping point` section, the last before `## Composition`, says what to show and what to ask when it stops. A return reports the stop with a [stage outcome](ports/README.md#stage-outcome): accepted, verified or implemented is `done`; limited or ready with limits is `done-with-limits`; blocked is `blocked`. None of them silently merges, deploys or publishes.

## Ask before moving on

When an activity finishes its job, it:

1. presents what it wrote and where: the artifact, section or revision, with links or paths, and its line under `## Expertise by step`;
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
- **`continue`:** inside the implement, test and review loop, the step hands off without asking; the loop asks once the change is verified, at `review`.

<!-- BEGIN GENERATED: activity-stops -->
<!-- Generated by python scripts/work_types.py --write; do not edit by hand. -->

| Activity | Stop | What it does when its step ends |
| --- | --- | --- |
| `intake` | `ask` | presents its result, names the next step and asks before moving on |
| `define` | `check` | shows its output and stops; only the user's answer accepts it, and a standing go-ahead does not |
| `plan` | `check` | shows its output and stops; only the user's answer accepts it, and a standing go-ahead does not |
| `analyze` | `check` | shows its output and stops; only the user's answer accepts it, and a standing go-ahead does not |
| `design` | `check` | shows its output and stops; only the user's answer accepts it, and a standing go-ahead does not |
| `implement` | `continue` | hands off to the next step without asking, inside the implement, test and review loop |
| `fix` | `continue` | hands off to the next step without asking, inside the implement, test and review loop |
| `test` | `continue` | hands off to the next step without asking, inside the implement, test and review loop |
| `review` | `ask` | presents its result, names the next step and asks before moving on |
| `release` | `ask` | presents its result, names the next step and asks before moving on |
| `run-incident-response` | `ask` | presents its result, names the next step and asks before moving on |
| `run-postmortem` | `ask` | presents its result, names the next step and asks before moving on |

<!-- END GENERATED: activity-stops -->

**Every stop shows what the step consulted.** Whatever its kind, a step that wrote code or a document ends by showing its [expertise list](composition.md#search-expertise-per-section): the skills it loaded and those it found but did not load, with the reason. That is its line under `## Expertise by step` in the work record, which the step that opened the record wrote empty for it. A search with nothing loaded shows up here, for the user and for any audit of the run.

**A go-ahead covers what has been shown.** "Go ahead with your recommendations" accepts the output in front of the user and the next step it names. It does not accept a later `check` stop in advance: that step still shows its output and waits, because the user cannot accept what they have not seen. Under a standing go-ahead, `ask` and `continue` steps may carry on, each still loading its own skill.

## Handoff evidence

At each handoff, the next activity should be able to identify:

- the accepted outcome and scope;
- the current artifact and its authority;
- the revision or target actually checked;
- the evidence and its limits;
- the decisions still open and their owners;
- the next activity and stopping point.

Use the [`artifacts`](../../artifacts/SKILL.md) skill for the artifact contract and [artifact assurance](../../artifacts/references/assurance.md) for consistency and convergence. Use [implementation preparation](implementation-preparation.md) when implementation needs a dependency-ordered breakdown.

## Proportionality

A small fix can move directly from reproduction to repair and verification. A new product needs enough outcome, feasibility, requirements and design evidence before irreversible commitments. Do not invoke every activity for every change; the work type's route already sets which activities run and how deep. Once intake has stated the route, follow it, and change it only by saying so.

When a request changes from one stopping point to another, say so and apply the new activity. For example, a design discussion that becomes "build it" is an implementation request; a bug report that becomes "why is this happening?" is an investigation. Do not silently cross the boundary.
