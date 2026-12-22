# Postmortem follow-up

Start with the supported failure pathway from the incident review. Identify which condition a proposed action changes and why changing it should prevent recurrence, improve detection or reduce harm. This keeps the action tied to the incident's mechanism instead of turning the follow-up into a general backlog of desirable improvements.

Define how the control's effect will be observed before closing the action. Check that it reached the intended target and that the relevant behavior was exercised. If the same failure returns, investigate whether the action was incomplete, undeployed, bypassed, ineffective or based on an assumption that changed. A written, merged or closed action does not settle those questions.

## Modes and inputs

- **Interactive:** help owners choose actions based on the failure pathway and assess whether the proposed control will work.
- **Implementation:** make a scoped fix, telemetry/test/runbook change or rehearsal tied to an action's success criterion.
- **Recurring review:** compare action registers, code/config/runtime evidence and new incidents; update existing IDs, flag overdue/unverified controls and prepare bounded improvements. Do not auto-close actions from issue status alone.

Gather reviewed incident evidence, action history, owners, deadlines and applicable implementation scope. Preserve proposed versus accepted ownership and documented exceptions.

## Workflow

```mermaid
flowchart TD
  I["Incident mechanism and response gaps"] --> A["Action with causal rationale"]
  A --> O["Owner and priority"]
  O --> C["Code/config/procedure implementation"]
  C --> D["Delivery to intended targets"]
  D --> V["Outcome exercise or evidence"]
  V --> R["Residual risk and learning review"]
  R --> I
```

1. Reconstruct the supported failure and response gaps from the history. Identify unaddressed mechanisms and duplicate/related actions across incidents.
2. Propose correction, prevention, detection, mitigation/recovery, evidence-gathering and temporary-control cleanup actions where justified.
3. Prioritize by expected harm/risk reduction, recurrence likelihood, response cost, dependencies and implementation effort. Do not invent numeric confidence or savings without a method.
4. Define owner, tracking ID, due/review date, affected targets, causal rationale and verification criterion. Replace vague “improve” actions with observable changes/tests.
5. Check existing implementation before adding work. Prepare/apply changes within assigned authority using appropriate tests and delivery validation.
6. Verify the control on the deployed/intended target: regression/fault test, alert delivery, restore exercise, runbook execution, or observed invariant as applicable.
7. Compare new incidents with prior controls: not implemented, not deployed, not exercised, ineffective, bypassed, or changed assumptions are different findings.
8. Publish a follow-up report with stable action states and escalation of overdue material risk under local policy.

Check that action tables/search results actually relate to the incident, especially when items predate it or come from a shared tracking query. Preserve incident -> review -> action relationships and accepted ownership. Closure automation and tracker labels provide navigation, not proof of implementation or effect.

## Action register

| ID / source incident | Mechanism or gap | Action / class | Owner / acceptance | Priority / due date | Target / dependencies | Verification criterion | State / evidence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Populate from evidence | | | | | | | |

Useful action classes are correction, prevention, detection, mitigation, recovery, investigation and cleanup. Do not require one of every class regardless of the incident. A small set that interrupts concrete failure pathways is better than a large checklist.

### Weak and strong examples

| Weak | Specific and verifiable |
| --- | --- |
| Improve monitoring | Add admission-to-deadline completion coverage for the affected queue; a deliberately stuck item triggers the routed test alert within the agreed interval |
| Train people to avoid mistakes | Reject an empty target set before executing the mutating operation; regression tests prove empty input acts on no resources |
| Make rollback faster | Rehearse rollback from a representative release; the critical journey recovers within the agreed bound and the served identity is recorded |
| Fix memory | Bound the identified allocation/pool and run a workload soak demonstrating RSS and latency stay within the budget |
| Improve backups | Restore the application to an isolated target and verify invariants/journeys within RTO/RPO |

A training/documentation action can be useful, but should not substitute for a missing enforceable control when that control is feasible. Do not promise recurrence is impossible.

## Recurring analysis

Read current records and previous findings; avoid recreating a ticket per scan. Verify deployment/configuration rather than infer it from merged code. Flag missing evidence with the exact next test. Group repeated incidents by mechanism or failed barrier, not just similar titles/alert names.

If a completed action did not prevent recurrence, determine whether it addressed another pathway, was not deployed everywhere, was bypassed, degraded, or had wrong assumptions. Reopen/update the existing action where appropriate and retain its history. A new incident does not automatically prove every old action failed.

Report aging, blocked dependencies, verified outcomes and residual high-impact risk. Broadening checks/tests to other susceptible services is justified by a shared mechanism, not a blanket demand to audit everything.

## Traceable coordination

Maintain explicit incident -> review -> action links using the chosen tracker's relationship model. Use due/review dates to check progress, and stable labels/metadata to support retrieval without importing another company's tracker vocabulary. Missing auto-created follow-up records need reconciliation; a ticket created by a bot is not proof an owner accepted it.

Validate query provenance before using a task table: items older than the source incident may be unrelated historical backlog. Confirm their relationships and causal rationale rather than blindly attach or close them. Track owner reassignment and original age when moving actions between teams.

For shared-provider regressions, separate consumer contract fixes, provider compatibility checks, monitoring coverage and security-policy disposition. Removing the triggering filter restores handling but does not eliminate arbitrary-header coupling in other callers; dropping a proposed feature is a disposition, not proof every risk is resolved. Validate each accepted action at its own boundary.

## Completion evidence

Use proposed, accepted, implementing, locally validated, deployed, outcome verified, deferred or superseded states. Keep source incident links and original age when actions move between tickets. Close only with the stated success evidence or an explicit accountable disposition; keep residual risk visible.

**Acceptance cases:** ticket done but deployed behavior unchanged; duplicate actions across incidents; valid prevention verified by a fault test; repeated failure bypassing an earlier barrier; missing owner acceptance and evidence kept visible instead of invented.

Reference: [Google SRE postmortem culture and action follow-through](https://sre.google/workbook/postmortem-culture/).
