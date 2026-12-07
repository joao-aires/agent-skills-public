# Dispatch: start a delegate, review it and close it

Dispatch is the execution half of [delegation](delegation.md). Delegation owns when work leaves the current context, what the envelope contains, how independence is judged and how the contract degrades. This reference owns the mechanics: what to send, how to review it per task, how to run the final pass and what the orchestrator keeps.

## One implementing delegate per thread per phase

Dispatch one implementing delegate per thread per phase. The thread is the **work item** — an endpoint, a migration, a screen, a document — not the activity inside it. The implementer for that item writes the code and its tests, runs the checks and repairs its own red pipeline. Splitting code, tests and checks into separate delegates for the same item creates contexts that each rebuild the others' state. The rule bounds implementers, not passes: a per-task review, an integrated review and a verification are additional bounded passes on the same artifact, and they read the artifact rather than the implementer's work.

A new phase is a new delegate with a new context. `T1 · implementation` and `T1 · testing` are separate dispatches, even when the same person or host starts both. Reusing the implementation context for testing hides whether the handoff was complete.

Split by work item, not by activity inside it, and only where items are independent. Items that share a file set, a contract or an unsettled decision run sequentially or wait for the frontier. [Parallel increments](implementation-preparation.md#parallel-increments-optional) owns the dependency graph and merge rule.

## Roles and review points

| Role | Owns | Hands back | Does not |
| --- | --- | --- | --- |
| Implementer | The slice, its tests, the local repair loop, a green branch pushed when authorized | Result at a revision, evidence, deviations | Certify the change, accept findings, widen scope, merge |
| Reviewer | Findings on one slice or the integrated diff | Severity, location, impact and fix, without editing | Rewrite the change, decide validity, merge |
| Verifier | Acceptance evidence at a named revision | Checks run, failures, gaps, verified or not | Repair production behavior it certifies, accept the outcome |

Review each task when its slice reaches a reviewable revision, then run one final review over the integrated diff before handing the change to testing. A review per task catches local defects while the implementer still holds the state; the final review catches seams between slices. The orchestrator judges which findings are valid, the implementer fixes accepted ones, and a fix that changes production behavior gets a fresh review and verification of the changed surface.

Never self-certify. The delegate that wrote the change is not its reviewer or verifier, and a second pass in the same context is a re-read rather than assurance. Say which kind of pass happened where the result is recorded.

## The envelope in practice

Every dispatch carries these fields, filled with concrete values. A field that says "see the task" or "the latest artifact" is missing. The prompt below uses the same order.

| Field | Send |
| --- | --- |
| Thread | Work item and phase: `T2 export panel · implementation` |
| Outcome | Observable end state, including the denial or failure path that must also be true |
| Inputs | Artifact paths at a named revision, requirement IDs, standards and project commands; pointers, not pasted copies |
| Read | Short index of the accepted decisions and evidence the delegate must open |
| Acceptance | The commands, checks and observable criteria that will judge the result, at which revision |
| Workspace | Worktree, branch, base revision, write scope, and the files or decisions to leave alone |
| Authority | Read, write, commit and push permission; no merge, deploy or publish |
| Bounds | Attempt limit and the conditions that require a decision request |
| Return | The template below, including the artifact and its stopping point |

If a field cannot be filled, the work is not ready to dispatch. Return the missing decision instead of sending a delegate to discover it.

## Dispatch prompt

Use a stable shape so the delegate can act without an interview. Keep the detail in the linked sources.

```text
Thread: <work item> — <phase>
Outcome: <what is true when done, including the denial or failure path>
Inputs: <artifact paths @ revision>; <requirement IDs>; <standards and project commands>
Read: <short index of accepted decisions and evidence>
Acceptance: <commands and observable checks>; <protected behavior>
Workspace: <worktree> on <branch> from <base revision>; write <paths>; leave <paths> untouched
Authority: <read, write, commit, push>; no merge, deploy or publish
Bounds: <attempt limit>; return a decision request when <scope, acceptance or access is unresolved>
Return: the template below — artifact, result, evidence, stopping point, deviations, open questions, decision request
```

Name the revision, not the branch's latest state. Grant commit and push only when the work needs them; the delegate inherits the orchestrator's scope and cannot accept a decision or authorize a merge.

## Return template

```text
Result: <what is now true, in one short paragraph>
Artifact: <branch or PR @ revision>; <changed paths>
Evidence: <revision and environment>; <commands run with results>; <paths to logs or tests>; <what was not run>
Stopping point: <implemented, verified, or blocked on ...>
Deviations: <departures from the envelope, or "none">; <unrelated findings>
Open questions: <question and owner>
Decision request: <question, options with trade-offs, recommendation, what is blocked>
```

The result is a result, not a transcript. A decision request stops the delegate: it does not choose an option or start implementing the preferred one. When the thread moves to testing, the orchestrator assembles the implementation-to-testing handoff from the artifact, the evidence and the diff; the delegate does not restate the handoff.

## Isolation and duplicate work

Give every parallel work item its own branch and worktree from the integration base. Do not share a working tree, and do not let two delegates write the same file set. When a shared file such as a router, schema or lockfile must change, one named writer owns it for that period and the others request the change instead of editing it. Merge remains separately authorized.

Keep a claim record — thread, phase, delegate, branch, touched paths, revision and state — in the engagement state's delegated-execution section or the change record (the ECR work section or the PR description). Update it on dispatch and on return. Before starting another item, check the claim against the ready frontier, blocked items and the files the item will touch. Two delegates may read the same source. Repeating an investigation is duplicate work, while re-running an acceptance check is verification.

Background work is still an explicit dispatch. Start it only when its result is not needed for the orchestrator's next step, record what continues, and collect the return when it arrives rather than polling the transcript. A background delegate holds its file set until it returns or is stopped.

## Failure, retry and stop

Let the delegate run its phase's repair loop, bounded at two rounds on the same failing check or review finding without new evidence. At the dispatch level, a malformed or unusable return gets one re-dispatch with a sharpened envelope; a second failure escalates rather than starting a prompt debate.

Stop and return a decision request when:

- accepted behavior is ambiguous or two accepted decisions conflict;
- the fix needs a scope, design or acceptance change;
- access, credentials, a dependency or another writer blocks the work;
- the same failure repeats without new evidence;
- merge, deploy, publish or release authorization is being requested.

The orchestrator keeps the decisions that do not travel: which findings are valid, how conflicting findings resolve, scope and authority, integration and conflict resolution, the final claim about what the evidence supports, merge/deploy/publish, the user report and the engagement state.

## When the host is limited

[Delegation](delegation.md#degradation) owns the capability list. The mechanics change as follows, and the adaptation is recorded with the result.

| Missing | Run this way |
| --- | --- |
| Nesting beyond the first level | The orchestrator starts implementation and review as separate top-level dispatches; the implementer runs its checks and repairs inside its own context instead of starting another delegate |
| Background execution | Run the delegate in the foreground, keep the current thread stopped, and do not claim parallel progress |
| Separate workspace | Serialize writers by file set, name file hashes as the revision, and review the working-tree diff |
| Subagent surface | Run the pass in the current context, label it as sharing context, and do not call it independent review |
| Commit or push not authorized | Return the working tree and its hashes; review and verify that revision and record that it is uncommitted |

A missing capability changes the evidence, not the acceptance standard.

## Worked example

`T2 export panel · implementation` is ready on top of merged `T1`. The orchestrator creates `feat/export-panel` from `main@a1b2c3d` and dispatches:

```text
Thread: T2 export panel — implementation
Outcome: An authorized user exports the filtered result as CSV; an unauthorized request returns 403 and writes no audit row.
Inputs: design/export-panel.md @ 4f2a1c; REQ-12, REQ-13; tests/exports; project typecheck and lint
Read: accepted design, export contract and the T1 seam decision
Acceptance: export behavior, permission denial, no-audit-on-denial; typecheck; lint; manual ranged export
Workspace: wt/export-panel on feat/export-panel from main@a1b2c3d; write exports/ and tests/exports/; leave router and audit module
Authority: commit and push; no merge
Bounds: two repair rounds per finding; return a decision request if REQ-13 conflicts with the audit contract
Return: the template below — artifact, result, evidence, stopping point, deviations, open questions, decision request
```

The implementer returns `feat/export-panel@7c9d0e1` with the export path, focused tests and typecheck green, and records that the load test was not run.

Reviewer R1 gets the range `a1b2c3d...7c9d0e1`, the accepted design, REQ-12 and REQ-13, the repository standards and the checks already run — not the implementer's reasoning. It reports one high finding: in `exports/handler.ts:54`, the audit row is written before the permission check, so a denied export leaves a record. The orchestrator checks the finding against REQ-13, accepts it, and asks the implementer to fix it. The implementer moves the check, adds a denial regression test, re-runs the affected checks and returns `@8d1e2f3`.

Final reviewer R2 reads the integrated diff `a1b2c3d...8d1e2f3` and finds no material defects. It records one open question about the maximum export size. The verifier V1 starts from the requirements, the design and `@8d1e2f3`, runs the permission and export checks itself, exports ten thousand rows and observes the CSV and the absent audit row. It reports the stated acceptance verified, with a coverage gap for the hundred-thousand-row case, and does not repair the size limit. The orchestrator records the evidence and gap, closes the thread, and leaves merge to the owner.
