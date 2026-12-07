# Release note: what shipped, to whom, and what to watch

A **release note** records a delivery to a target for the people who must understand, operate or adopt it: users, operators and maintainers. It says what actually shipped and what the reader must do about it. It is not a marketing announcement and not a list of every commit.

| Field | Value |
| --- | --- |
| Set | Change record |
| Standard | [Keep a Changelog](https://keepachangelog.com/) and [Semantic Versioning](https://semver.org/) where the project uses them |
| Answers | What shipped to which target, and what must a user or operator do about it? |
| Absorbs | Changelog entries, breaking-change and deprecation notices, migration steps for consumers, known issues and release verification |
| Default home | The git provider release or `CHANGELOG.md`; a docs site or `docs/releases/` when that is established |
| Status | `draft`, `released` or `superseded` |
| Written by | `release` |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A reader who was not in the conversation must be able to answer:

1. What shipped, and to which target, environment or audience?
2. Who is affected, and what must they do differently?
3. What changed in behavior, contracts, configuration or data?
4. What breaks, migrates or needs action, and what downtime should they expect?
5. How was the release verified, and what remains unverified?
6. How do they roll back or recover if something goes wrong?
7. Where are the change record and the actual evidence?

## Contract

```markdown
# <Release or version>

## Summary
What shipped, for whom, and the target/environment.

## Changes
User-visible behavior, contracts, configuration, data and operating changes.

## Migration and compatibility
Required actions, deprecations, data changes and expected downtime.

## Verification
What was checked, at which revision/target, and what remains unverified.

## Rollback and recovery
The approved rollback/roll-forward path and its verification.

## References
ECR, PR, checks, deployment record, runbook and known issues.
```

Section rules:

- **Summary.** State the release identity, date, actual target and rollout state. An artifact built or merged is not necessarily deployed.
- **Changes.** Describe behavior, not a commit list. Group by category (added, changed, fixed, removed, security) and name breaking changes, changed defaults and required actions.
- **Migration and compatibility.** Give the operator or consumer the exact step and expected result. Link the migration or [runbook](runbook.md).
- **Verification.** Use past tense. Link the checks at the released revision and target. Distinguish pre-release checks, smoke checks and observed production behavior.
- **Rollback and recovery.** State the approved path and who may execute it. Do not invent a rollback that was not tested or authorized.
- **References.** Link the ECR, PR, release artifact, deployment record and runbook using the [link rules](../quality-bar.md#4-resolvable-navigation).

### Status and history

- A release note is written for an actual delivery. It is **draft** before the target action, **released** after verified promotion and **superseded** by a later release.
- Do not label a merged change as released, or a passing CI run as production verification.
- Keep one current note per delivered version or target. When a later release supersedes it, preserve the historical note and mark it superseded. Do not rewrite released notes.

## Write it well

Write for the reader who consumes the release, not the team that built it. Put breaking changes and required actions first. Separate "built" from "released" and "verified."

- Use consistent versioning and a stable changelog format. Where the project follows Semantic Versioning, the version number must agree with the breaking changes listed.
- Leave internal refactors out of user-facing news unless they change behavior, performance or operation.
- Link detail in the ECR and PR rather than copying them. Link the previous and next release where useful.
- Keep secrets and internal identifiers out of a published note.

A change record describes one change; the release note is the delivery view across one or more changes. The standing documents the change affected, such as the README or a runbook, are updated in their own homes, and the note links them.

Common failures:

- marketing copy in a technical release note;
- a commit list with no user meaning, or "various fixes";
- no breaking-change or migration warning;
- "released" based on a merge or build;
- no target or rollout state;
- missing rollback or recovery;
- rewriting past entries;
- leaking secrets or internal identifiers.

## Readiness checks

Read the note as a consumer or operator:

- Do you know what changed and whether it affects you?
- Are breaking changes and required actions obvious and listed first?
- Are the target, version and rollout state clear?
- Does the verification name the revision and target, and separate checks from observed production behavior?
- Is an approved rollback or recovery path stated?
- Can you reach the authoritative detail through working links?

If the note only lists commits, it is not a release note.

## Handoff

The operations reader needs the target, changes, migration and compatibility, verification, rollback and references. The user reader needs the behavior change and the required action. A release note does not prove production success; link the observed state. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

```markdown
# 2.4.0 — 2026-11-18

## Summary
Released to production for all tenants at 10:30 UTC; rollout complete.

## Changes
- Changed (breaking): `GET /orders` now pages with `cursor` instead of `offset`. `offset` returns 400.
- Added: order export as CSV from the admin console.
- Fixed: duplicate confirmation emails after payment retries.

## Migration and compatibility
API clients replace `offset` with the `next_cursor` value from the previous page. See the migration guide.

## Verification
Contract tests and smoke checks passed at `a1b2c3d` on production. Export observed working for two pilot tenants; large exports (>100k rows) unverified.

## Rollback and recovery
Redeploy 2.3.2 through the release pipeline; the on-call lead may approve. No data migration to reverse.

## References
ECR-57, PR #812, deployment record DEP-2291, export runbook.
```
