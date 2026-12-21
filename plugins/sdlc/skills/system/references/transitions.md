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
| Postmortem | Intake | Learning actions change a requirement, design, control or runbook; an emergency fix needs its ECR backfilled | Postmortem, action register, follow-up work items, backfilled ECR |
| Design (spike) | Intake | The spike's question is answered in an ADR, proposed or accepted, resting on a research report with its sources | The research report, the ADR and the new work items it implies, always and without being asked; nothing ships |
| Maintenance / postmortem | Design (reopen) | A signal, incident or review changes an assumption or reveals a gap | Incident/postmortem, ECR update, new decision |

Signals from operation start maintenance work, and the activity that processes each signal raises a work item at `intake`; [work types](work-types.md#signals-that-start-maintenance-work) maps each signal to the work types it raises. Maintenance activities notice problems and raise work; delivery activities carry it out. `run-quality-review` and `run-security-review` stop at work items, and `fix` and `implement` make the change on the route `intake` returns. `run-dependency-maintenance` also starts during delivery when an update is due. None of them requires a full lifecycle. `review` closes implementation: it is the gate before merge, on the way to testing. Security, privacy and governance are **methods** that attach to the activity that owns the decision and evidence; they do not form a separate phase.

## Follow the stated route

Once `intake` has stated a route, the route is the plan for that piece of work. Each step runs by loading the activity that owns it and following it to its stopping point. A light step loads its activity too, and records its check. When a step ends and [asks before moving on](#ask-before-moving-on), the next activity it names is the next step on the route, not whichever skill looks closest.

- **A standing document changes in the activity that writes it.** The PRD changes in `define`, the SRS in `analyze`, the SDD, design specification, API specification and ADRs in `design`, the project plan in `plan` and the test plan in `test`; each type reference's `Written by` row names its writer. Editing one by hand from another activity skips that activity's impact analysis, expertise search and stop. The status lines `deliver` keeps in the project plan are bookkeeping, not content.
- **Skipping a step is a change of route, said out loud.** When a step looks unnecessary, name it, say why and ask, or send the request back to `intake` to reclassify. Do not skip it silently.
- **Expertise serves a step; it does not replace one.** A design, framework or writing skill loads inside the activity's [expertise search](composition.md#search-expertise-per-section). Loading it first and working from it, with no route stated, skips the route.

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

## Stopping points

Each activity states its stopping point in its own words. A return reports it with a [stage outcome](ports/README.md#stage-outcome): accepted, verified or implemented is `done`; limited or ready with limits is `done-with-limits`; blocked is `blocked`.

- **Intake** stops at one outcome with its reasons: ready, needs-clarification, escalate-to-product, deferred or rejected. A ready outcome carries the work type and its route.
- **Define** stops at an accepted PRD, or a proposed one with named open decisions.
- **Plan** stops at the requested planning result: milestones, a readiness answer or a breakdown into tickets.
- **Analyze** stops when requirements and acceptance are ready for design, or at the precise open decision.
- **Design** stops when the target is accepted, limited or blocked; it does not implement.
- **Design validation** stops at validated, limited or blocked; it does not become implementation verification.
- **Implementation preparation** stops at the breakdown when that is the request.
- **Implement** stops at a pushed change with green checks and every review comment settled. **Fix** includes the authorized code, checks and commits within its flow. **Run quality review** and **run security review** stop at work items and change no code. None of them silently merges, deploys or publishes.
- **Test** stops at the verification result and evidence gaps.
- **Review** is an activity for code changes: `review` reports standards and spec findings, `test` supplies evidence, and documents are checked by the activity that owns them. It stops at findings; source edits, posting and merge require their own authority.
- **Release** stops at readiness or the named authorized delivery action.
- **Run compliance assessment** stops at the assurance assessment.

## Ask before moving on

When an activity finishes its job, it:

1. presents what it wrote and where: the artifact, section or revision, with links or paths;
2. names the next activity that fits the result, and why;
3. asks the user whether to continue to that activity or change something in what was just done.

When the next activity is one only the user can start, such as `release` and the `run-*` activities that are user-only in the client, suggest the command instead, for example "Run `/release` when you want to release M1". Continue only on the user's answer. A suggestion is not the question, and an available skill is not consent. A change request reopens the work just finished. In an unattended run with no one to ask, return the result and the proposed next activity without starting it.

### When the question tool is unavailable

Use the client's question tool when it has one. When the tool is missing, fails or comes back cancelled (some clients cancel it in non-interactive runs), ask the same question in plain text at the end of the reply, with the options and your recommendation, and stop there. A cancelled question is not an answer: do not take the recommended option, choose for the user or continue into work that depends on the answer.

### Ask the user to check the work

After `define`, `analyze` and `design`, the stop is where the user checks the work, so it must give them something to judge:

- **Show it.** The documents or sections written, with paths or links, each ending with its `## Sources and expertise` table, and for `design` the [validation evidence](../../artifacts/references/software-types.md#validation-evidence) for each type, such as the prototype to click through.
- **Put decisions as options.** Each open decision with its options, their trade-offs and a recommendation.
- **Ask specific questions.** "Should a viewer be able to export, or only the owner?" lets the user answer; "Any feedback?" does not.
- **Accept on the answer.** A document becomes `accepted` only on the user's answer. Silence, an unattended run or the agent's own review leaves it `proposed`.
- **Revise and show again.** Feedback reopens the work: revise the documents or evidence, then show the new revision with the questions that remain. Repeat until the user accepts or stops.

`plan` stops the same way, with the plan as the thing to judge. Its question is whether this is the right way to execute the work. Later stops ask narrower questions: [`deliver`](../../deliver/SKILL.md) asks only for the go-ahead and model use for the first batch, and `release` names the exact action and target it asks to perform.

**Exception:** `implement`, `test` and `review` run as one loop. Inside it, the activities hand off to each other without asking; the loop asks once the change is verified.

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
