---
name: run-security-review
description: >-
  Activity that assesses code, configuration and data flows for security and privacy weaknesses
  and stops at evidence-backed work items, each with the weakness, the threat, a suggested work
  type and a risk tier, without changing code. Applies when someone asks whether something is
  secure or to harden it, a change handles credentials, personal data or untrusted input, a
  security concern is raised about existing code, or a scanner or review finds a weakness in it.
user-invocable: true
disable-model-invocation: true
metadata:
  kind: activity
  domain: security
  phase: maintenance
  scope: generic
  invocation: user
---

# Run security review

Assess code, configuration and data flows for security and privacy weaknesses, and stop at evidence-backed work items. `implement` carries out each remediation with [software-security](../software-security/SKILL.md).

Read [system](../system/SKILL.md) for scope and stopping point. External signals are a different job: CVE alerts, dependency advisories and leaked, expiring or due credentials belong to [run-security-maintenance](../run-security-maintenance/SKILL.md).

**Signals.** A security review processes internal security and privacy weaknesses found in code, configuration and reviews. It raises improvements, and a hotfix when a weakness is being exploited. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

"Harden this endpoint" with a known weakness and a clear goal can go straight to `intake` as an improvement. An open question, such as "is this secure?", starts here.

## At a glance

- **First:** name the code and data flows in scope as the focus and where the work items go, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) with these subjects: the stack's language and framework, authentication and identity, data privacy, and the hosting platform. Show the list and load what applies.
- **Produces:** prioritized work items: weakness, evidence, threat, verification, suggested work type and risk tier.
- **Stops at:** the work items, or the finding that no weakness worth acting on was found. It fixes no code, rotates no credentials and certifies nothing.
- **Next:** Load the `intake` skill for each item; the `run-incident-response` skill when a weakness is being exploited; the `run-security-maintenance` skill for dependency and credential findings.

## Trace the threat

Trace how untrusted input reaches the valuable action or the sensitive data in scope. Identify the actor the application believes it is serving, how that identity was verified, where permission is checked, and which components can read or change the resulting data. Include alternate routes such as background jobs, direct API calls and exports when they reach the same operation. [Software security](../software-security/SKILL.md) holds the boundary, identity and abuse references to draw on.

For a security-sensitive diff, read [security diff review](references/security-diff-review.md) for the change-specific checks, removed-code history, blast radius and coverage gaps.

From the trace, name a plausible failure or abuse path and its impact. Rank findings that can change access, expose data, corrupt state or prevent an important operation above the rest. A scanner supplies evidence about one class of weakness. Check whether its finding applies to the actual application before raising it.

## Write each weakness as a work item

For each weakness worth acting on, write a work item that `intake` can classify without the review conversation:

- **Weakness.** What is exposed, where, and the component that owns the missing protection.
- **Evidence.** The trace, files, configuration or reproduction, and what is demonstrated versus theoretical.
- **Threat.** The attacker's starting position, the path and the impact, with confidence.
- **Verification.** The legitimate operation that must keep working and the attempt that must fail.
- **Suggested work type and risk tier.** Usually an improvement; R3 when it touches authentication, personal data or money; a hotfix when it is being exploited, with the live impact handed to [run-incident-response](../run-incident-response/SKILL.md).

Order the items by consequence and evidence. Report residual risks and the boundaries you could not check: an unassessable area is not a clean bill of health. Dependency findings and credential authority go to `run-security-maintenance`. Fixing code, rotating credentials, rewriting authentication, accepting risk and certifying compliance each need their own scope and evidence.

## Stopping point

Stop at the prioritized work items, or at the finding that no weakness worth acting on was found, with what was traced and what was not. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the items and where they are recorded, and ask whether to take one to `intake` or change something.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Security and privacy.** For platform-specific threat, identity, supply-chain and privacy depth, use installed security and privacy expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
