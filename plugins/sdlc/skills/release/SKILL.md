---
name: release
description: >-
  Activity that prepares, reviews or verifies an application release or deployment, whether
  merge-triggered continuous deployment or an explicitly authorized target action, and stops at
  the readiness assessment or the observed deployment outcome. It drafts the release note from
  history. Applies when someone asks to prepare or cut a release, write release notes, check
  readiness to deploy, verify a rollout or roll back; a bare request prepares and reports
  rather than deploying.
user-invocable: true
disable-model-invocation: true
metadata:
  kind: activity
  domain: delivery
  phase: deployment
  scope: generic
  invocation: user
---

# Release

Prepare or perform an authorized release and stop at the requested readiness assessment or observed deployment outcome.

Read [system](../system/SKILL.md) for scope and stopping point. For the artifact this activity produces, read the [release note reference](../artifacts/references/types/release-note.md); to draft it from commits, pull requests and change records, read [release notes from history](references/release-notes-from-history.md).

## At a glance

- **First:** name the release and target as the focus and the stopping point, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) on the work record's `Profile:` line and the delivery platform, the package ecosystem and the target environment. Show the list and load what applies.
- **Produces:** the [release note](../artifacts/references/types/release-note.md), the ECR's delivery section and, for an authorized action, the observed deployment outcome.
- **Stops at:** the readiness assessment or the named authorized delivery action and its observed result. Nothing beyond the authority granted.
- **Next:** Load the `run-postmortem` skill after a hotfix; otherwise operation, whose signals raise new work at the `intake` skill.

## Establish the release boundary

Resolve the requested stopping point before touching a target:

| Mode or request | Result and execution boundary |
| --- | --- |
| Continuous deployment | The merge, tag or pipeline trigger is the release event. Readiness gates and the accepted pipeline policy authorize it; do not invent a second manual approval. Verify the rollout and served outcome after the trigger. |
| Preparation or readiness review | Return a concise release assessment by default; do not mutate a target. |
| Authorized publish, deploy or recover action | Execute against the identified target through the established CLI/MCP/pipeline. |
| Rollback or recovery request | Use the identified recovery path; a mutating recovery still requires the named target and its authorization. |

Under continuous deployment there may be no separate release command. The activity still applies to the release event: what merge will trigger, which artifact and target it selects, whether the gates and recovery path are ready, and what evidence proves the served outcome. If no release-specific decision or verification remains, do not invoke this activity. Delivery-pipeline design and testing guidance can cover the pipeline and behavior evidence.

Identify exactly what is being released, where it will run or be distributed, and which configuration belongs to that target. Connect the artifact to its source revision and check results. Review the changes that survive replacing application code, especially schema/data changes and effects in external systems, because these determine whether rollback is sufficient.

## Readiness and authority

Readiness establishes what success will look like in the target, how a failed rollout will be contained, and whether the recovery path is usable. Authorization is a separate decision: use the project's established policy, environment approval or explicit user instruction rather than inventing a second ceremony. In continuous deployment, the accepted merge and pipeline policy is the authorization. Do not turn readiness into a redundant approval gate. Preserve established authorization across a sequence. An unspecified target or action blocks execution, and an emergency action does not widen the scope.

A green pipeline, a reviewed configuration or a locally built artifact is readiness evidence, not proof that the target serves the intended revision.

Before claiming readiness, confirm that every accepted requirement ID has evidence or an explicit blocker with an owner. Do not convert a missing acceptance row into a pass because the change was small, and do not claim release readiness from a subset of the requirements set.

## Execute an authorized action and verify

1. Serialize mutations as required and record their actual effects.
2. Verify the served revision, critical journeys and async/cache paths. A successful job alone does not establish customer success.
3. Stop or recover when verification fails. Do not continue promotion on the assumption that a later stage will correct it.

Record prepared, released, deployed and target-verified states separately in the change record with actual artifact and target evidence when authorized.

Release authority is not delegable. The release delegate executes the authorized action and verifies the result. It does not decide that authorization exists, widen the target or accept a failed verification. Give it the [delegation](../system/references/delegation.md) envelope with the exact target and action. Authorization is read from the project's policy or the user, never inferred from a green pipeline.

## Recover deliberately

Keep a usable rollback or roll-forward route: the previous artifact and configuration, compatibility constraints, and a clear recovery input. Reverting application code does not undo data writes or delivered events. Prefer a compatible forward fix when reversal would lose data, and point to the application's runbook and continuity design when restoration is required. Claim production recovery only for mechanics actually exercised in a safe environment.

## Report

Report configured, prepared, released, deployed and target-verified states separately, with the artifact identity, target identity and remaining gaps. A generic release request does not automatically authorize merging, production deployment or data restoration.

Apply [artifacts](../artifacts/SKILL.md) to the ECR sections this activity uses or produces, and [coordination storage](../artifacts/references/storage/coordination.md) to locate the authorized filesystem or connected-provider authority. Resolve and update the mapped release note, changelog, runbook or SLO using [artifact homes](../artifacts/references/homes.md) and the repository artifact home map. This does not require an issue or permit unrelated writes. Do not invent provider syntax or claim unverified recovery.

## Stopping point

When readiness is established and the action is not yet authorized, ask one explicit question that names the action, the artifact and the target, for example "Deploy `web@4f1c2e9` to production now, with rollback to `web@a1b2c3d`?" Do not ask "Shall I proceed?". After a release, move the [project record](../system/references/project-record.md#keeping-it-current), when there is one, to the next milestone, and [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the release record and where it lives, and ask whether to continue to the operating activity that follows or change something. That activity is `run-production-readiness-review` before a service is depended on, or `run-operations-review` and `run-product-feedback-analysis` once it is in use. When the plan has another milestone, offer its `analyze` step too.

## Composition

- **Stack.** For the runtime, data and observability consequences in the affected technology, use installed stack expertise when it is available.
- **Operations platform.** For provider-neutral pipeline stage, promotion, gate and recovery design, and for the selected provider's mechanics, use installed delivery pipeline and operations platform expertise when they are available.
- **Security and privacy.** For the security of CI/CD workflows in scope, use installed workflow-hardening expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
