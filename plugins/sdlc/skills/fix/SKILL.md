---
name: fix
description: >-
  Repairs a bug or regression with a regression test and stops at a verified change. Use for bugs,
  errors, hotfixes, "a user says X happens" or "customers complain that…".
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: implementation
  scope: generic
  invocation: both
---

# Fix a defect

Repair a defect from reproduction through verified repair, and stop at the requested source change with its evidence. Use this repair method when a source change is authorized. Fixing is corrective change (ISO/IEC 14764) and sits in implementation, whether the defect was reported from operation or turned up during delivery.

Read [system](../system/SKILL.md) for scope and stopping point. Confirm the requested stopping point and scope. For an active service incident, use available run-incident-response expertise for impact, mitigation and recovery.

**Route.** Fix is the implementation step of the bug and emergency-fix [work types](../system/references/work-types.md): for a bug it reuses the reproduction and impact check from the light analysis and design, and for an emergency fix it ships first and leaves the ECR for `intake` to backfill. When a report reaches fix directly, such as "a user says X happens", do the light [intake](../intake/SKILL.md) pass first and state its route in one line ("Bug, R1: intake → analyze (light) → design (light) → fix → test → review → release"). A report that turns out to ask for behavior nobody specified is a feature; say so and route it through intake.

1. Establish intended behavior from the report, existing contracts, decisions and affected callers. Separate observations from hypotheses. Use [defect diagnosis](../diagnosing-bugs/SKILL.md) to reproduce the failure and test the likely cause. If reproduction is unavailable, record the evidence and limits before proposing a repair.
2. Choose a focused correction. Use [minimal change](../system/references/minimal-change.md) for the smallest correct repair; it does not excuse missing safety or evidence. Trace which existing paths use the changed condition or state transition, including what happens after errors, retries or cancellation when applicable. Preserve behavior that the request leaves in scope. Use relevant design expertise when the repair changes a contract, state transition or boundary. Apply [implementation preparation](../system/references/implementation-preparation.md) when ordering work or verification needs care.
3. Use [Git contributions](../git-contributions/SKILL.md) for the authorized source change. Add a regression test at the narrowest faithful seam that fails on the unrepaired code and passes after the repair, and record that you saw it fail; an existing test that already turned red counts only when it covers the reported path. Verify the original failure path and the affected existing behavior identified during design with [change verification](../test/SKILL.md). Recheck after repairing failures.
4. Use [artifacts](../artifacts/SKILL.md) and [engineering workspace](../artifacts/references/storage/coordination.md) for the handoff. Record the intended behavior, cause or remaining uncertainty, repair, actual verification and next action. Update authorized issue or PR views when applicable. Keep incident recovery and deployment claims tied to their own observed evidence.
5. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the change, its evidence and where they are recorded, and ask whether to continue to the next activity, usually `review` or `release`, or change the repair.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For interface, data or protocol design depth when the repair changes a contract, state transition or boundary, use installed discipline expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
