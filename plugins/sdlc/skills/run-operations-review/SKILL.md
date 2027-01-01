---
name: run-operations-review
description: >-
  Recurring review of capacity, retention, backups, expiring access and runbook ownership. Use
  when a periodic operations review is due or production drift needs checking.
metadata:
  kind: activity
  domain: operations
  phase: maintenance
  scope: generic
  invocation: both
  version: '2.0'
---

# Operations review

Review the operating conditions that drift between feature changes, and stop at accountable findings or bounded remedies.

Read [system](../system/SKILL.md) for scope and stopping point. Cover capacity, retention, expiry, ownership and procedures. For each check, establish which decision its result can trigger and the evidence needed to make that decision. A check with no useful response creates recurring reporting work without improving the system.

**Signals.** An operations review processes recurring causes and drift: trends across incidents, capacity, expiry and ownership. Its findings become bugs or improvements through `intake`. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

Compare the current observation with the previous finding and local policy. Preserve unresolved age, exceptions and ownership so a repeated run follows work through rather than rediscovering it as new. Keep the review finite and return accountable findings. Deeper remediation can be a separate scoped action.

## At a glance

- **First:** name the services and checks in scope as the focus and the review record you will write, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) with these subjects: the platform and services under review (registry, databases, backups, scheduled environments) and the project's stack. Show the list and load what applies.
- **Produces:** a review record in the [review register](references/review-register.md): per check the measured value, window, result, action, owner and due date.
- **Stops at:** accountable findings or bounded remedies. Without a configured target and action policy it returns candidates and patches and deletes nothing.
- **Next:** Load the `intake` skill for each finding that needs a bug or improvement; the `run-incident-response` skill when a check shows active impact.

## Modes and general purpose

- In interactive work, explain review findings and resolve local policy/ownership decisions.
- For setup build a risk-based review register and automate stable checks.
- During features/maintenance update capacity, retention, ownership and procedure requirements affected by the change.
- In recurring review runs consume the last reviewed revision/register, collect current evidence, update stable findings and prepare bounded remedies.

Cleanup/resource mutations need a configured target/action policy. Without one, return candidates and patches rather than deleting anything.

The general value is preventing operational debt and reducing toil, not reproducing a project's calendar. Prefer event-driven checks after configuration/releases/ownership changes, backed by periodic review for drift. Retire checks with no decision value and measure whether automation reduced manual effort without weakening outcomes.

## Establish the review

Discover services/environments, owners, resource inventories, local schedules, quota/retention policy, active incidents, and prior exceptions. Start from the project's actual checklist rather than imposing a fixed weekly/monthly calendar.

For a new checklist, assign cadence based on failure consequence, rate of change, expiry lead time, and available automation. Explicitly label proposed cadence or thresholds until adopted.

Use [references/review-register.md](references/review-register.md) to record the review. Mark inaccessible or incomplete evidence as unknown, not healthy.

## Review relevant domains

| Domain | Check | Deep-work handoff |
| --- | --- | --- |
| Registries/artifact stores | Quota, growth, largest consumers, retention behavior, unexpected repos/tags | Scoped cleanup below |
| Databases/cache/storage | Free capacity, growth rate, utilization, quota/mount pressure, projected exhaustion | `analyze-capacity-cost`, `run-incident-response` |
| Backups | Job success, newest point, coverage, retention, restore-test age | [Runbook reference](../artifacts/references/types/runbook.md) and continuity/disaster-recovery design |
| Dependencies/security | Update queues, failed checks, overdue/unshipped findings | `run-security-maintenance` |
| Credentials/access | Expiry lead time, accountable owners, duplicate records, stale grants | `run-security-maintenance`, local access policy |
| Observability | Collection health, repeated errors, noise and silent gaps | `software-architecture` observability guidance; recurring hygiene through this review |
| Scheduled environments | Sleep/wake behavior, timezone, consumers/jobs, backups, controller conflicts, alerts | `analyze-capacity-cost`; JVM specialist only for Java |
| Documentation/ownership | Runbook correctness, links, known problems, service/owner changes | Update local guidance or map gaps |

Do not expand a targeted review into every domain unnecessarily. For a comprehensive review, state coverage and skipped areas explicitly.

## Capacity and cleanup

Use trends and growth rate alongside current free space. Estimate time to exhaustion only with sufficient data and state its assumptions. Apply locally defined thresholds. Fixed GB or percentage values from another project are not portable.

Before deleting artifacts, establish references from every relevant running/desired deployment, release/rollback inventory, retained builds, and retention obligations. A naming-pattern mismatch does not prove an artifact is unused. Prioritize large candidates, report expected savings, and use supported retention/dry-run tooling when available.

Preserve current and required rollback artifacts, backup recovery points, and unmerged source work. Verify actual storage/object counts and normal image pulls or jobs after cleanup. Cleanup and history rewriting are different operations.

## Scheduled cost optimization

Check which workloads opt in, which controller owns replicas/suspension, and which jobs keep running. Verify wake-up and downstream consumers before expanding schedules. Coordinate monitoring for expected downtime and preserve backup execution. Do not apply development sleep policy to production or shared integration environments by assumption.

## Close the review

Record measured value, timestamp/window, policy comparison, result, action, owner, and due date. Carry forward unresolved exceptions without losing their original date. Automate stable read-only checks where useful and link the deeper runbook for remediation.

For retired features/services, coordinate consumer migration, remaining jobs/data, access revocation and resource/documentation cleanup with change-verification expertise. Age or naming alone is not evidence that a live dependency can be removed. Routine supported-version reviews can identify upgrade work separately from vulnerability deadlines.

## Stopping point

Report completed checks, unknowns, material exceptions, changes made, and next review. A housekeeping review is complete when its findings are accountable. Deeper remediation can remain explicitly tracked. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the review record and where it lives, and ask whether to continue to the next activity or change the review.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Operations platform.** For provider capacity, retention, cost and supported-version mechanics, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
