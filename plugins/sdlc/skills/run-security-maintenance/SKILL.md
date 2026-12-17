---
name: run-security-maintenance
description: >-
  Rotates and revokes credentials and fixes vulnerabilities between releases. Use when a CVE
  alert fires, a secret leaks or expires, or a rotation is due.
metadata:
  kind: activity
  scope: generic
  invocation: both
  phase: maintenance
  domain: security
---

# Run security maintenance

Maintain the two security surfaces that change without a feature release: credentials and vulnerabilities. Stop at verified remediation or retained residual risk.

Read [system](../system/SKILL.md) for scope and stopping point. This is an operations activity, not a security design or compliance assessment. Design decisions belong to [software-security](../software-security/SKILL.md), weaknesses found in the code itself to [run-security-review](../run-security-review/SKILL.md), and applicability and evidence to [run-compliance-assessment](../run-compliance-assessment/SKILL.md).

**Signals.** Security maintenance processes security advisories: CVE alerts, scanner findings, leaked or expiring credentials. It assesses exposure first; a routine remediation becomes a standard change and an exploited one an emergency fix, recorded through `intake`. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

Both surfaces follow the same operating loop: establish the authoritative inventory, connect each item to the actual consumer or deployed artifact, remediate within authority, verify the real target, and retain the residual risk.

## At a glance

- **First:** Run the [expertise search](../system/references/composition.md#search-expertise-per-section) with these subjects:  the secret manager and credential stores, the scanners and package ecosystems, and the deployment platform. Load what applies, and record the list in the `## Sources and expertise` table the step hands in.
- **Produces:** remediation in the authoritative systems (detector, secret manager) and metadata-only records; the durable summary goes in the ECR or an operations review.
- **Stops at:** verified remediation or retained residual risk with an owner. Rotation, rollout and risk acceptance stay within the job's authority.
- **Next:** The `intake` skill to record a standard change or emergency fix; the `run-incident-response` skill when impact is live.

## Choose the work

- **Credentials:** inventory, issue, rotate, revoke and retire secrets, keys and certificates. Read [credentials](references/credentials.md) for the lifecycle, [secrets architecture](references/secrets-architecture.md) for delivery design and [credential record](references/credential-record.md) for the metadata record.
- **Vulnerabilities:** triage scanner findings against the resolved component, image or deployed artifact, then remediate and rescan. Read [vulnerabilities](references/vulnerabilities.md), [patch management](references/patch-management.md) and [remediation record](references/remediation-record.md).
- **Recurring review:** reconcile both inventories with previous findings, retain original deadlines and ages, and prepare bounded changes. Do not reset a finding's age or accept risk merely to clear a dashboard.

## Operating rules

- Use the authoritative system of record for credential metadata and scanner findings. Link it. Do not create a competing Markdown copy.
- Keep secret values out of reports, tickets, logs and generated artifacts. Record metadata and status, not values.
- Connect each finding or credential to the affected service, artifact and environment before deciding severity or remediation.
- Execute rotation, revocation, rollout, status and risk acceptance only within the job's explicit authority.
- Verify the replacement credential or fixed artifact is actually used by every affected consumer or target. A successful update, build or scan is not proof of closure.
- Hand an exposed credential or active exploitation path to [run-incident-response](../run-incident-response/SKILL.md) when impact is live.

## Completion evidence

Report the inventory scope, findings by target, actions, verification, overdue or blocked work, residual risk and owner. Distinguish discovered, issued, migrated, verified, revoked, fixed, deployed and closed states. Use the ECR or [Run operations review](../run-operations-review/SKILL.md) for the durable summary. Keep the detector and secret manager as the operational authorities. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show what you changed and recorded, and ask whether to continue to the next activity or change something.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Operations platform.** For the chosen provider's credential stores, images and deployed targets, use installed operations platform expertise when it is available.
- **Security and privacy.** For supply-chain auditing and vulnerability triage depth, use installed security expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
