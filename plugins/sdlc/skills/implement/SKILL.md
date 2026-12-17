---
name: implement
description: >-
  Builds one ready change or ticket in small verified increments, with tests and an independent
  review, and stops at a pushed change with green checks. Use when work is ready to build.
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: implementation
  scope: generic
  invocation: both
---

# Implement

Implement the agreed slice in verified increments and stop at a pushed, green change with every review comment settled.

Read [system](../system/SKILL.md) for scope and stopping point. Use the [local implementation flow](references/local-flow.md) when client commands are missing, use [Git contributions](../git-contributions/SKILL.md) when the work needs a worktree, and read [verify before asking](references/verify-before-asking.md) before handing the change to [test](../test/SKILL.md) and [review](../review/SKILL.md).

Implement builds one ticket. Given several tickets or a milestone, use [`deliver`](../deliver/SKILL.md), which runs this activity once per ticket.

## At a glance

- **First:** name the ticket or change as the focus and the record you will update, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) with the stack the ticket touches (language, framework, database, platform), test-driven development and the design sections it implements as subjects. Load what applies before the first increment, and record the list in the `## Sources and expertise` table the step hands in; a brief from `deliver` names the subjects and the skills it found, and you check your own list as well.
- **Produces:** the code and its tests in verified increments, the ECR implementation and verification sections or the pull-request description, with the expertise list recorded there.
- **Stops at:** a change verified by the `test` and `review` skills, shown with its `## Sources and expertise` table, then pushed with green checks once the user agrees. No merge, deploy or publish.
- **Next:** Load the `test` skill straight after each increment, without asking, then the `review` skill on the verified change; findings come back here. Once verified, suggest `/release` to the user when delivery is requested.

## Establish the starting point

Read the accepted requirements, design, affected code, tests and project commands, including how to start the application locally. Identify the target revision or, in a non-versioned workspace, the file hashes and environment. If the accepted context is missing or contradictory, stop at the precise blocker instead of guessing.

Read the planned verification with the acceptance cases: which tests, at which level, through which journeys, with which data and environments. When a change that needs more than a unit test arrives without that plan, draft it with [test design](../test/references/test-design.md) and record it before writing code.

State the slice: what will be true afterward, what must not change and what is explicitly deferred. When the ticket needs ordering before edits, use [implementation preparation](../system/references/implementation-preparation.md) inside this ticket; breaking a milestone into tickets is `plan` work. A deliberate shortcut goes in the [deferral ledger](../system/references/deferral-ledger.md).

## Work in verifiable increments

Before adding code, apply the [minimal-change ladder](../system/references/minimal-change.md): do nothing, reuse, delete, simplify, then add the minimum that works. Safety, accessibility and evidence are not the parts to trim.

1. **Build one behavior at a time.** Keep the change inside the accepted scope and the repository's existing structure and conventions.
2. **Write the tests with the code.** Add the planned tests for the behavior in the same increment, at the narrowest faithful seam. Prefer a focused test, command or request over a broad end-to-end run when the narrower check proves the claim; add integration or journey tests where the plan crosses a boundary.
3. **Run the relevant checks as you go.** Use the project's actual typechecker, linter, test command or build. If a tool is unavailable, say so rather than pretending it ran.
4. **Run the full relevant suite at the end.** Record failed, skipped and unavailable checks.
5. **Refactor in small, behavior-preserving steps.** For an improvement or a refactoring, keep regression checks green after each step, so the change to structure stays separate from any change to behavior.
6. **Keep unrelated cleanup out.** If you find an unrelated defect, report it or create a separate change. Do not bundle it silently.

When the authorized work contains independent slices, read [parallel increments](../system/references/implementation-preparation.md#parallel-increments-optional) before starting workers or branches. Parallel agents and branches require explicit authorization. The mode changes neither the stopping point nor merge authority.

## Use the client when it exists

When the client supports `/tdd`, a typechecker, a review command, a commit or a PR flow, use them within the granted authority. When it does not, use the local implementation flow and inline checks. A missing slash command is not permission to skip verification or review.

## Run the change, then test and review it

At the end of an increment, start the application locally with the project's documented commands (README, AGENTS.md, task runner or the setup record) and load the [`test`](../test/SKILL.md) skill straight away, without asking the user. Local runs, local test data and local browsers are in scope; deployments, writes to shared or external systems, messages and paid or production services are not, unless separately authorized. If the application cannot start, that is a finding to diagnose and repair, not a reason to stop silently.

Testing returns findings in the same shape as review findings. Decide whether each is valid, repair the valid ones and hand the new revision back until acceptance holds or a decision only the user can make is needed. Then load the `review` skill for the verified change. Implementation, testing and review are one unit: the user is asked once, when the change is verified. Read [verify before asking](references/verify-before-asking.md) for the loop, its bounds and what to present.

When the host allows separate contexts, testing and review run as their own delegates and start from artifacts, not from this context; their brief names the `test` or `review` skill on its [`Activity:` line](../system/references/dispatch.md#dispatch-prompt), and hand them the revision, the requirement IDs, the design and the planned verification. Local checks you wrote are fast feedback, not certification. Without a separate context, load the `test` skill here and follow it, recording that it shares context; [where a step runs does not change which skill it uses](../system/references/transitions.md#follow-the-stated-route).

When this activity runs as a delegated context, it is the implementation delegate for one thread and owns the change from the first slice to a pushed branch with green checks and every review comment settled. Keep the pipeline watch and the comment resolution here, because they continue work already in this phase.

## Review before pushing

Load the [`review`](../review/SKILL.md) skill for the diff after testing has verified it, with its depth set by the risk tier. The review comes from a context that did not write the change; hand it the diff range, the accepted requirement IDs and design, the standards, the verification result and the stopping point. When the host allows no independent context, load the `review` skill here and follow it, label the result a self-review and record the limitation.

Use [artifact assurance](../artifacts/references/assurance.md) for convergence with the accepted documents. You decide whether each finding is valid and make the fixes; a finding is an argument, not authority over an accepted decision. A fix after review goes back through testing, then through [review again](../review/SKILL.md#review-the-fixes-again) for the changed surface before it merges.

## Ask once, when the change is verified

When testing and review have settled, present what changed, how it was tested (commands, journeys, results and evidence) and what was not checked. Then ask whether to open the pull request or continue, or to change something. Do not ask between implementation, testing and review, and do not ask earlier unless a decision only the user can make blocks the work. When the request or work order already grants push and pull-request authority, that grant answers the question: report the same summary and continue.

## Record and commit

Record the implemented behavior, deviations, checks and remaining gaps in the change record. Link implemented behavior to the requirement IDs it satisfies where the record cites them, and name the affected ID instead of silently changing a promise. Use the [artifact quality bar](../artifacts/references/quality-bar.md) for links. Commit only when the repository and authorization support it. In a non-versioned workspace, use the local revision form instead.

Keep one small, append-only block in the change record or pull-request description: the revision, the slice statement, the commands run with their results, the environment and known-flaky checks, and each attempt against a failing check or review comment with its outcome. A resumed context reads that instead of your transcript, and it is what you return when the work stops.

## Watch the pipeline to green

When the user agrees and the change is pushed, watch the pipeline here. Read the failing step's output rather than the whole run, and quote the line that supports the diagnosis: a long log is not evidence, the failing assertion is. Do not edit files another writer is holding.

The pipeline reports each failing check, the actual cause and whether it is code, configuration, environment or a flaky check, with the log line that supports the claim. Fix code and configuration failures. Do not weaken a test, skip a check, widen a timeout or disable a rule to make a red check green: a check that now asserts less is not a passing check. Retry a flaky check once and record the retry.

Stop after two repair rounds on the same check, or when the failure needs a decision, access or authority you do not have, and report it. Green proves the checks passed at that revision. It does not prove the behavior is correct.

## Resolve review comments

When the pipeline is green, work through the pull-request comments here. Read each thread with its prior replies, the accepted decisions and the checks already run, then classify every comment before changing code:

| Comment | Action |
| --- | --- |
| Valid against the standards, requirements or evidence | Fix it and link the change |
| Incorrect or based on a misreading | Reply with the evidence; do not change the code |
| A question | Answer it |
| Conflicts with an accepted decision or with another comment | Escalate as a decision request; do not split the difference |

A reviewer comment is a claim, not authority. Check it against the accepted decision, the requirement and the repository standards: valid is not the same as agreeable, and resolved is not the same as fixed.

After a fix, re-run the affected checks and the review pass for the changed surface. If accepting the comment changes accepted behavior, reopen the decision instead of editing to match.

## Stopping point

Stop when the change is verified and reviewed, then committed and pushed once the user agrees, the checks are green at the pushed revision and every review comment is fixed, answered or escalated with a decision request. Return the branch and revision, how the change was tested, the checks that passed, each comment's disposition, the remaining gaps and any open decision. Merge, deploy and publish remain separately authorized.

When there is no repository or no push authority, the work stops short of that point: report the verified and reviewed local change and its checks, and name push as the missing step rather than calling the work complete. Suggest `release` when delivery is requested.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For interface, service-contract, data or AI design depth the ticket touches, use installed discipline expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
