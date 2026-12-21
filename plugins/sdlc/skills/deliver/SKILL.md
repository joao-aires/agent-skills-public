---
name: deliver
description: >-
  Coordinates a milestone's ready tickets, each on its own route and context, and builds nothing
  itself. Use for "build milestone M1" or "work through the ready tickets".
user-invocable: true
metadata:
  kind: workflow
  domain: delivery
  phase: cross-phase
  scope: generic
  invocation: both
---

# Deliver: build a set of ready tickets

Deliver coordinates ready tickets, usually one milestone, until each is merged or blocked, then runs one integrated review and stops to ask before release. It is the coordinator, not a builder: each ticket runs its own route in its own context, and deliver writes no product code, tests or standing documents.

Read [system](../system/SKILL.md) for scope and authority. [Delegation](../system/references/delegation.md) owns when work leaves this context and what the envelope carries. [Dispatch](../system/references/dispatch.md) owns the dispatch prompt, per-task review, the return record, retries, capability tiers, the conflict rule and what changes when the host is limited. Deliver links them and does not repeat them. [Implement](../implement/SKILL.md) remains the executor for a single ticket.

When deliver takes over, say so: name the milestone or ticket set as the focus, the tracker and project plan you will update, and that the epic's issue, its work record, holds the current focus.

Once loaded, deliver's steps hold whoever builds a ticket: a delegate, a worktree session, or you under the declared [inline fallback](#when-the-host-is-limited). The first-batch question comes before any code. Every ticket passes `test` and its light checks before it merges. The integrated review runs before any merge question, without being asked. The run ends with the release question.

Once loaded, deliver's steps hold whoever builds a ticket: a delegate, a worktree session, or you under the declared [inline fallback](#when-the-host-is-limited). The first-batch question comes before any code. Every ticket passes `test` and its light checks before it merges. The integrated review runs before any merge question, without being asked. The run ends with the release question.

## Entry

The tickets are ready when `plan` cut them in the [work-order](../system/references/ports/README.md#work-order) shape. Each one cites its sources (SRS IDs, design sections, screens, ADRs), and has acceptance, dependencies, predicted touched paths, a risk tier and, when `plan` assigned them, a capability tier and a check. A ticket without its sources goes back to `plan` or `intake`. Do not fill the gap with a guess.

Confirm the integration target and the authority before the first batch: which branch tickets merge into (an integration branch or the project's normal flow), and which grants the user gives for commit, push and merge into that branch. Merging to the main branch, release, deployment and contacting people need their own grants.

## Where state lives

Deliver adds no artifact of its own. Its state lives in the homes the project already has. Status goes to the tracker or to the default branch, where anyone can read it; only code, with the standing-document edits each ticket makes, waits on the integration branch for release.

| What deliver keeps | Home |
| --- | --- |
| Each ticket's status (ready, in progress, in review, blocked, done) | The tracker issue's state |
| Branch, PR, evidence, deviations | The PR description, plus a short result comment on the issue |
| Rulings | A comment on the ticket; the ECR if it changes a standing document |
| Decisions handed to the user | A decision request on the ticket, ticket marked blocked |
| Milestone view (step, what's next, what's done) | The project plan's milestone status and ticket index on the default branch, which link the tracker rather than copy its status |
| Current focus ("delivering M1, step 3, waiting on T7") | The epic's [work record](../system/references/work-record.md), its issue: the route line and [engagement state](../system/references/work-record.md#when-the-work-needs-an-engagement-state) on the default branch |

Without a tracker, each ticket's issue file in `docs/issues/` is its tracker entry and work record, following the [artifact homes](../artifacts/references/homes.md) for the project. To recover after a context compaction or in a new session, reread the tracker, the epic's issue with its route line and engagement state, and the project plan on the default branch and `git log` on the integration branch, and resume from them. Do not resume from memory of the conversation.

## Run the loop

1. **Take the frontier.** The frontier is the set of tickets whose `depends_on` have all merged.
2. **Decide parallel or sequential** for each frontier ticket. Run it in parallel when its write paths are disjoint from the active tickets' paths and it changes no shared state that an active ticket also changes: migrations, contracts, lockfiles, generated files, standing documents. When write sets overlap on shared state, sequence it after the current owner. An overlap in ordinary source files may still run in parallel under the [conflict rule](../system/references/dispatch.md#isolation-and-duplicate-work): ownership guides where each change goes, and the ticket that merges second rebases and fixes the conflict.
3. **Assign the tier and the check** before dispatch (below).
4. **Brief the ticket** with its work order. Point at the PRD, SRS IDs, design sections and ADRs at a named revision, and list the interfaces it consumes and produces. Name the document sections the ticket implements and the validation evidence it must match: the prototype screens, the contract-probe calls, the evaluation cases and thresholds or the usage examples. Name the subjects of its [expertise search](../system/references/composition.md#search-expertise-per-section), the stack it touches and the sections it implements, with the skills you found for them in this session's list or "none found", and tell the worker to search its own list and load what applies before writing code. Do not paste history or the conversation.
5. **Run the ticket's own route** from the [work-type data](../system/references/work-types.md) in a separate context per ticket (a subagent or a worktree session), on its own branch and worktree. Place the worktrees where [Git contributions](../git-contributions/SKILL.md#establish-the-target-and-workspace) says. That means a quick `intake` check (tickets cut by `plan` arrive ready) in which intake also makes the light checks that the SRS IDs and design sections the ticket cites still hold, then `implement`, `test` and the ticket's check. The builder loads each activity the route runs, starting with what its At a glance block says first; a ticket without its test result and its light-check line does not merge. The epic's ticket route in the work-type data owns this sequence. The ticket merges into the integration branch or through the project's normal flow once its check passes.
6. **Record the result** in the homes above. When a result changes something a dependent ticket relies on, such as an interface, a path or an accepted assumption, update that ticket before it starts.
7. **Repeat** from the new frontier until every ticket is merged or blocked.

**Wait while workers run.** While tickets run in the background, keep the turn open and wait for their returns; do not end the turn with "building now, I'll report back". On some hosts ending the turn ends the run. Stop only at the points this workflow names: the first-batch question, a decision request that blocks every frontier ticket, or the end of the milestone.

**First batch.** Before any code is written, show the first batch, also when you will build the tickets yourself: each ticket, whether it runs in parallel or sequentially and why, its tier, the model each tier will use as the host reports it and its check. Ask two things only: whether to start, and whether the model use is right. `plan` already asked whether the plan is right, so a "go ahead" given to `plan` is not this answer: show the first batch and ask anyway. A change to the tickets, their order or their scope goes back to `plan`, not into this question. After the user agrees, continue on your own and report at the end, or sooner on a stop.

## Choose the tier before dispatch

Before dispatch, assign each ticket a capability tier according to what the work involves. Choose by the likely total cost of finishing the ticket, including retries and review rounds, not by price per token. A cheap model that needs three attempts can cost more than a stronger one that gets it right the first time.

- `deep`: judgement, gate-deciding or high-risk work.
- `standard`: exact, well-specified work.
- `light`: lookups, searches and mechanical edits.

Use only these three names. A tier is not a model. When the host lets you set the model per delegate, propose a model per tier: lighter for `light` work, stronger for judgement-heavy `deep` builders and for every reviewer. When it cannot, say so: every tier then runs on the host's default subagent model. Show the model for each tier in the first-batch question, named as the host reports it; the user's answer accepts or changes the mapping. The default subagent model can differ from this session's model, so check the host's setting or name the model in the dispatch; never claim a default you have not checked, and say so when the host does not report it. Once the first workers return, confirm the model they ran on and correct what you told the user if it differs. [Dispatch](../system/references/dispatch.md#choose-the-capability-tier) owns how to check. Reviewers run at least at `standard`, on the stronger model where the host lets you choose. [Dispatch](../system/references/dispatch.md#choose-the-capability-tier) owns the tiers for every delegate.

**Calibrate.** For the first few tickets, record tokens and rework rounds in the result comment. Move similar later tickets up or down a tier when the record shows the estimate was wrong. Calibration corrects the heuristic for the tickets still to run. It is not a way to pick a ticket's tier after it has run.

## Check each ticket

- **CI and the project's checks on every ticket.** They are the referee. A worker's report that the change works is not enough.
- **`test` on every ticket.** The ticket's result names the tests it added or changed for its behavior and the verification result at its head revision.
- **A light-check line in each ticket's PR description.** One line per light check intake made, such as "analyze (light): FR-booking-002 still holds; no requirement impact" and "design (light): SDD §5.2 holds; no design impact".
- **An independent grader for R2 and R3 tickets and gate-deciding tickets.** It runs read-only in a fresh context and checks each acceptance criterion against the ticket's head revision. It reports and does not fix.
- **Fixes reviewed again before merge.** A ticket whose review findings were fixed merges only after the fixes pass [review again](../review/SKILL.md#review-the-fixes-again); so does a late change, and the fixes for the integrated review's findings.
- **[Review](../review/SKILL.md) stays the gate.** The integrated review at the end covers the seams between tickets that no single check sees.

## Settle rulings, stop for decisions

Settle small ambiguities yourself, such as a field name the design left open or which of two equivalent test helpers to use. Record each ruling on the ticket: what you decided, why, and what it costs if it is wrong. When a ruling changes a standing document, record it in the ECR as well.

Stop and ask for scope changes, design decisions, anything irreversible, anything security-sensitive and anything outside the worktree. When a ticket needs a real design decision, the delegate returns a [decision request](../system/references/ports/README.md#decision-request) for `design` or the user. Mark that ticket blocked, put the request on it and continue with the other frontier tickets. Tickets that depend on the blocked one wait.

## Finish the milestone

When every ticket is merged or blocked, run one integrated [review](../review/SKILL.md) over the milestone's diff on the integration branch, at the `deep` tier in a context that built none of it. It runs without being asked, before any question about merging the integration branch. Route accepted findings back to the owning ticket's route.

Then stop. Report what merged, what is blocked and on which decision, the rulings made, the calibration record, the model each tier actually ran on and the evidence at the integration head. Update the project plan's milestone status and the engagement state, and every other page that states status: the README, the docs index and any guide that says what is built, merged or pending. Search the docs for the milestone and status words to find them. When the milestone later merges to the main branch, update those pages again in the same change, so none still says "not merged". End with the release question, asked explicitly: name the milestone, the integration head and its evidence, and ask whether to release it, which the user starts with `/release`. `release` runs only when the user starts it. Deliver does not release, deploy or merge to the main branch on its own.

## When the host is limited

Build inline only as a named fallback, when the host has no separate contexts at all. Say so before the first batch ("inline fallback: no subagents available") and record it on each ticket. Run the tickets one at a time, each still on its own branch with its own commits, its light checks and its light-check line in the PR description. Without worktrees, serialize writers. [Delegation](../system/references/delegation.md#degradation) owns the adaptations. A missing capability changes the evidence and the speed, not the checks.

## Anti-patterns

- **Building in the coordinator.** Writing a ticket's code here when separate contexts exist, or without declaring the inline fallback.
- **Loaded, then not followed.** Loading deliver and then building without the first-batch question, a ticket without `test`, a milestone without the integrated review, or an end without the release question.
- **Fixes merged unreviewed.** Merging a ticket or a late change whose review fixes no second review has read.
- **Plan's go-ahead taken for the first batch.** Starting code on the answer to `plan`'s question.
- **Parallel by worker count.** Splitting work that is not independent because workers are available. Parallel work saves time, not tokens.
- **Models mapped silently.** Running tiers on models the first-batch question did not show, or inventing tier names beyond `deep`, `standard` and `light`.
- **Every tier on the default.** Leaving every tier on the host's default model when the host lets you set one per delegate, without proposing a mapping.
- **An unchecked model claim.** Telling the user the tiers run on "the model this session uses" without checking what the host runs delegates on.
- **Ending the turn while workers run.** Leaving with "I'll report back" while background tickets are still running.
- **Worktrees outside the project.** Creating ticket worktrees in a sibling directory or a system temporary folder.
- **A ledger beside the tracker.** Keeping status in a new file that drifts from the tracker.
- **Pasted history.** Briefing a ticket with the conversation instead of pointers at a revision.
- **Silent design choice.** Settling a design decision as a "ruling" instead of returning a decision request.
