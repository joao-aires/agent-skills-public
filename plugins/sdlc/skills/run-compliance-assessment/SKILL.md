---
name: run-compliance-assessment
description: >-
  Activity that runs a scoped compliance assessment and stops at an assurance assessment:
  applicability and boundary, controls mapped to owners and evidence, gaps, a disposition and
  what is not claimed. It covers GDPR, CCPA/CPRA, SOC 2 and SaaS subprocessor, residency, export
  and deletion evidence, and data protection impact assessments (DPIAs). Applies when a new
  regulation, audit, contract or platform change creates an obligation, someone asks whether a
  regulation or framework applies, needs a DPIA, prepares for an audit or a customer security
  questionnaire, or the discussion turns to lawful basis, retention, data subject rights,
  subprocessors or control evidence.
user-invocable: true
metadata:
  kind: activity
  domain: governance
  phase: maintenance
  scope: generic
  invocation: both
---

# Run compliance assessment

Run a scoped compliance assessment and stop at the assurance assessment. It records what applies, which boundary and controls are in scope, what evidence exists, what gaps remain and who owns the next decision. It does not certify the service, express an audit opinion or replace legal judgment. It is periodic governance assurance of the running product, and it can also run before a release or at design time.

Read [system](../system/SKILL.md) for scope and authority, and the [assurance assessment reference](../artifacts/references/types/assurance-assessment.md) for the record this activity writes.

**Signals.** A compliance assessment processes external obligations: regulation, audits, contracts and platform changes. Its gaps become features, improvements or standard changes through `intake`. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

When the assessment takes over, say so: name the regime and service boundary as the focus, the assurance assessment you will write (and, for a DPIA, the privacy section of the [security and privacy design](../artifacts/references/types/security-and-privacy.md) it draws on) and the expertise you use.

[Software security](../software-security/SKILL.md) owns the engineering protections, [run-security-review](../run-security-review/SKILL.md) finds weaknesses in the code, and [run-security-maintenance](../run-security-maintenance/SKILL.md) owns credential and vulnerability operations. This activity owns applicability, control and evidence mapping, and the assessment disposition.

## Establish applicability and scope

Read the actual service, data flows, contracts, customer commitments, jurisdictions, providers and existing controls. Separate a legal obligation, a contractual commitment and an engineering safeguard. Record unknowns and the owner who can resolve them.

Fix the period, population, service boundary and exclusions before mapping controls. A framework checklist without that scope is not an assessment.

## Reading path

| Need | Read |
| --- | --- |
| General applicability, control derivation and evidence design | [Compliance design](references/compliance.md) |
| GDPR processing, rights, retention and provider consequences | [GDPR](references/gdpr.md) and [applicability notes](references/applicability-and-decisions.md) |
| CCPA/CPRA applicability, consumer rights, sale/share and service-provider terms | [CCPA/CPRA](references/ccpa.md) |
| SOC 2 service commitments, criteria and operating evidence | [SOC 2](references/soc2.md) and [controls and evidence](references/controls-and-evidence.md) |
| SaaS subprocessors, DPAs, residency, export/deletion, audit logs and Type II evidence | [SaaS evidence](references/saas-evidence.md) |

Select only the regimes and evidence types the actual service, cohort and request require. A compliance programme is not the union of every available reference.

## Assess controls and evidence

Map each applicable requirement to the boundary, control, owner, operating frequency and evidence. Distinguish design, implemented, operating and independently examined states. Prefer existing controls and project records; do not create a parallel compliance universe.

Check whether the evidence is current, covers the defined population and period, and actually demonstrates the control. Gaps remain gaps; a policy, screenshot or green dashboard does not establish operating effectiveness. Record exceptions, remediation, owner and review date.

For SaaS subprocessor, DPA, residency, export/deletion, audit and Type II questions, use [SaaS evidence](references/saas-evidence.md) rather than treating a trust page or provider report as the service's own control.

## Data protection impact assessment

A DPIA is an assurance assessment of one processing activity. Under GDPR Article 35 it is required when processing is likely to result in a high risk to people; use the [GDPR reference](references/gdpr.md) to establish whether that applies. Take the data inventory, flows and privacy analysis from the security and privacy design rather than re-deriving them; a privacy threat model supports a DPIA but does not replace it. Record the necessity and proportionality reasoning, the risks to people, the measures and the residual risk, and name who must be consulted.

## Stopping point

Stop at the assurance assessment: applicability, scope, controls, evidence, gaps, disposition and owner, including what is not claimed. Hand engineering changes to the activity that owns them (`design` with `software-security`, or `implement` through `intake`), and [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the assessment and where it lives, and ask whether to continue to that activity or change the assessment. Certification, legal advice, consultation with a regulator and external submission stay outside this activity unless separately authorized.
