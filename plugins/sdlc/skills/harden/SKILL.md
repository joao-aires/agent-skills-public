---
name: harden
description: >-
  Activity that removes or bounds a concrete security or privacy weakness in a feature, diff or
  repository, and stops at verified remediation or a reported gap. Applies when someone asks to
  secure or harden something, a change handles credentials, personal data or untrusted input, a
  security concern is raised about existing code, or a review or scanner finds a weakness in it.
user-invocable: true
disable-model-invocation: true
metadata:
  kind: activity
  domain: development
  phase: maintenance
  scope: generic
  invocation: user
---

# Harden

Remove or bound a concrete security or privacy weakness in the requested scope, and stop at verified remediation or a reported gap. Hardening is preventive maintenance, and it also starts during delivery when a change exposes a weakness.

Read [system](../system/SKILL.md) for scope and stopping point. Use [verification](../test/SKILL.md) for verified remediation and seek matching security/privacy expertise when available.

**Signals.** Harden processes internal security and privacy weaknesses found in code and reviews. It raises improvements, which enter `intake` and follow the improvement route, with harden as its implementation step. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

## Assess and remediate within scope

Trace how untrusted input reaches the valuable action or sensitive data in scope. Identify the actor the application believes it is serving, how that identity was verified, where permission is checked, and which components can read or change the resulting data. Include alternate routes such as background jobs, direct API calls and exports when they reach the same operation.

For a security-sensitive diff, read [security diff review](references/security-diff-review.md) for the change-specific checks, removed-code history, blast radius and coverage gaps. Remediation and verification stay in this activity.

Use that trace to identify a plausible failure or abuse path and its impact. Prioritize findings that can change access, expose data, corrupt state or prevent an important operation. Scanners can supply evidence about a particular class of weakness. Investigate whether a finding applies to the actual application before selecting a fix.

Apply bounded fixes within the request at the component that owns the protection. Verify both the legitimate operation and the attempt that must fail, including relevant ownership/tenant denial, invalid input and secret handling. A hidden control or a rejected frontend action does not establish that the underlying operation is protected.

Use vulnerability prioritization and remediation expertise for dependency findings, credential management expertise for credential authority, and specialist reviews within their coverage.

Report residual risks and unverified boundaries. Live credential rotation, authentication rewrites, risk acceptance, merging and legal/security certification each require the corresponding scope and evidence. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the remediation or gap report and where it lives, and ask whether to continue to the next activity, usually `review`, or change something.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Security and privacy.** For platform-specific threat, identity, supply-chain and privacy depth, use installed security and privacy expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
