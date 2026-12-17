---
name: run-postmortem
description: >-
  Runs an incident postmortem and stops at learning actions with owners. Use after an incident
  is mitigated, when incidents repeat, or to ask how to prevent one.
metadata:
  kind: activity
  scope: generic
  invocation: both
  phase: maintenance
  domain: operations
---

# Postmortem

Run one learning loop for facilitation and follow-up, and stop at supported actions with owners and verification criteria.

Read [system](../system/SKILL.md) for scope and stopping point. Reconstruct what happened from evidence, explain the conditions that allowed impact, derive specific actions, and verify them on the real target. The review can establish recovery while leaving part of the cause unknown.

**Signals.** A postmortem processes recurring causes: repeat incidents and postmortem findings. Its actions become bugs or improvements through `intake`, which also backfills the ECR of an emergency fix. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

For writing the artifact this activity produces, read [postmortem reference](../artifacts/references/types/postmortem.md) for structure, conventions and review.

## At a glance

- **First:** Run the [expertise search](../system/references/composition.md#search-expertise-per-section) with these subjects:  the stack and platform behind the incident's timeline and contributing factors. Load what applies, and record the list in the `## Sources and expertise` table the step hands in.
- **Produces:** the [postmortem](../artifacts/references/types/postmortem.md) with its evidence ledger and action register.
- **Stops at:** supported actions with owners and verification criteria. It closes no action from a ticket status.
- **Next:** The `intake` skill for each learning action and for the backfilled ECR of an emergency fix.

## Choose the mode

- **Facilitation:** build the timeline and evidence ledger, interview only where a gap matters, and draft the review. Read [facilitation](references/facilitation.md) and the [facilitation guide](references/facilitation-guide.md). For proxy/security or detection-gap incidents, use the [worked review](references/proxy-security-review.md) when useful.
- **Follow-up:** turn the supported failure pathway into actions, owners and verification criteria, then track implementation and effect. Read [follow-up](references/followup.md) and the [follow-up guide](references/followup-guide.md).
- **Recurring review:** compare incident histories, action states, overdue controls and recurring patterns. Do not auto-close an action from a ticket status.

## Working rules

- Separate trigger, contributing conditions, propagation, detection, response and recovery. Do not force a single root cause or a fixed five-whys chain.
- Separate confirmed impact from plausible exposure; preserve unknowns and conflicting evidence.
- Keep the review blameless: explain the information and controls available at the time, not individual failure.
- Define actions with a causal rationale, owner, target and observable completion criterion.
- Verify the control on the deployed or intended target: regression/fault test, alert delivery, restore exercise, runbook execution or observed invariant.
- Distinguish proposed, accepted, implementing, locally validated, deployed, outcome-verified, deferred and superseded states.
- Use the [postmortem contract](../artifacts/references/types/postmortem.md) for the durable review and the incident/issue tracker for action tracking.

## Completion evidence

Deliver the postmortem, evidence ledger, unanswered questions, action register, owner states and verification results. Link the source incident and preserve original action age when work moves between tickets. A written or merged action is not proof that the failure mode is controlled. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the postmortem and where it lives, and ask whether to continue to the next activity, usually `intake` for each learning action, or change the postmortem.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Operations platform.** For the platform behavior behind the timeline and contributing factors, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
