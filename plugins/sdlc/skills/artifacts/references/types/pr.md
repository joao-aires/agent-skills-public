# Pull request: the reviewer's view

A pull request description helps a reviewer understand the diff and decide whether it is safe to merge. The pull request owns the submitted implementation and its review evidence. The ECR owns the evolving engineering account, and an issue owns intended work and coordination. The pull request is written for the reviewer; it is not a note for the author's future self and not a second ECR.

| Field | Value |
| --- | --- |
| Set | Change record |
| Standard | None formal; the Git provider's pull request or merge request, and the repository's contribution template where one exists |
| Answers | Why does this diff exist, what does it change, and is it safe to merge at the current head? |
| Absorbs | Reviewer focus, validation evidence at the head, migration and rollback notes, design deviations |
| Default home | Git provider |
| Status | Draft, ready for review, merged, closed |
| Written by | `implement` or `fix` through `git-contributions` |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). A reviewer who has not read the conversation or the private ECR must be able to understand why the change exists, what actually changed, what could break and what was checked at the current head.

## Reader questions

A reviewer must be able to answer:

1. Why does this change exist, and what should the review focus on?
2. What actually changed, and what behavior is intentionally preserved?
3. What design or contract impact matters?
4. What was validated, at which revision and environment?
5. What risk, migration, release or rollback concern remains?
6. Where are the authoritative requirements, design and issue?

## Contract

This record is the [work record](../../../system/references/transitions.md#the-work-record) of a hotfix, until its ECR is backfilled: when it is, the route line shown in the template sits directly under its title, and every step on the route updates it.

Use the repository's existing contribution template where present. If none exists, use this structure:

```markdown
Route: hotfix — fix ✓ → test ▸ → release → run-postmortem
Situation: API service (backend); API; Go, PostgreSQL

## Why
The problem and the linked intent (ECR, issue or product brief).

## What changed
The actual behavior, affected boundaries, and caller or consumer compatibility.

## Design impact
Significant current-versus-target differences, diagram or ADR changes,
rationale, and departures from the accepted proposal.

## Validation
Exact revision, commands or scenarios, observations, failures and coverage
limits. Evidence must be at the current head.

## Release and risk
Migration, compatibility, observability, recovery, rollout, and remaining risk.

## Expertise by step
One line per step: the subjects it searched, the skills it loaded, and any found but not loaded, with the reason.
```

Section rules:

- **Why.** Lead with the concrete problem and the resulting behavior for someone outside the conversation, and say where the reviewer should focus. Link the authoritative intent. Do not assume the reader can open a private ECR; include a short self-contained summary.
- **What changed.** Describe the actual diff as behavior, not the plan and not a file list. Name changed defaults, accepted inputs, new failure behavior and compatibility effects when they matter to a reviewer. Say what did not change.
- **Design impact.** Call out significant current-versus-target differences, actual diagram or ADR changes, the rationale and any departure from the accepted design. If there is no design impact, say so and link the evidence.
- **Validation.** Give the exact revision or head SHA, the command or scenario, the environment and the observed result. Link CI, logs or review evidence. State failed, skipped and unavailable checks. Distinguish local, CI and deployed evidence. A check at an older head does not establish the current head.
- **Release and risk.** Include migration, compatibility, observability, recovery, rollback and rollout only when material. State what is not claimed: merged is not deployed, and passing CI is not user-visible verification.

### Links

Use the [link rules](../quality-bar.md#4-resolvable-navigation). A pull request body links:

- the head commit or SHA, and the base if useful for the cumulative diff;
- the ECR, issue or PRD that owns the intent;
- the checks, CI run or review evidence at the current head;
- affected diagrams or ADRs, and reconciled canonical documents where changed;
- any follow-up issue for remaining work.

Do not write "the ECR" or a bare SHA. If the ECR is private, give a self-contained reviewer summary and say that the link requires access.

### Visibility

A public pull request must be useful without exposing private workspace content. Keep a short scope, acceptance and test-evidence summary in the description. Link the private record only if the audience can access it. Do not paste the ECR body, private user data or internal decision history into a public review.

## Write it well

Lead with the reason and the reviewer's decision, not a file-by-file tour. Keep the pull request small enough to review, and split unrelated cleanup into its own change. Update the description whenever the head changes. Answer review comments in the pull request, not only in chat. Keep scope and status consistent with the linked [issue](issue.md): the issue holds intended work, the pull request holds the actual diff.

Common failures:

- an empty or "fixes bug" description;
- a summary that describes the plan rather than the diff;
- hidden design or contract changes;
- "tests pass" without the revision or result;
- a merge described as a release;
- unrelated refactors bundled into the change;
- stale validation after a new push;
- review comments answered only in chat.

## Readiness checks

Apply [artifact assurance](../assurance.md) to the cumulative base-to-current-head diff, not just the latest commit. Compare the actual diff with the description and the accepted ECR intent. Report a precise description finding when editing is not authorized. Merge and approval authority stay with the repository policy and the authorized person or host.

The pull request is ready for review when every answer below is yes:

- Does the reviewer know why the change exists and what to focus on?
- Does the description match the actual cumulative diff and the accepted intent?
- Can the changed behavior be traced to acceptance?
- Are design deviations, compatibility, migration and canonical-document changes clear?
- Are the checks from the current head, not an earlier run, with failures and skips stated?
- Can a reviewer reproduce the validation?
- Are the remaining risk and the release path explicit?
- Does every cited source open?

## Handoff

The reviewer needs the why, what changed, design impact, validation, release and risk, and links. Whoever deploys needs the migration and rollback notes. A merged pull request is not a released or verified production change. See [handoff](../../../system/references/handoff.md).

## Example

> **Why.** Rapid language changes can persist an older selection. The state writer completes out of order, so a slower earlier write can overwrite a newer choice. Linked ECR: [language preference persistence](https://example.invalid/ecr).
>
> **What changed.** The existing state owner now applies a monotonic revision guard and ignores a completed write older than the newest applied revision. The public preference shape and storage key are unchanged.
>
> **Design impact.** No architecture, data-ownership or journey change. No C4, sequence or ADR update; the existing state owner remains the authority boundary.
>
> **Validation.** Head `app@<full-sha>` ([commit](https://example.invalid/app/commit)). `npm test -- language-preference` → 12 passed, 0 failed. Before the fix: 2 failed (rapid-change convergence and rejected-save preservation). CI run linked at this head. Not exercised: real browser quota failure and production telemetry.
>
> **Release and risk.** No migration. A rejected save still preserves the previous selection; user-facing failure feedback remains open with the product owner. Not deployed. Merge and release remain with the maintainer.
