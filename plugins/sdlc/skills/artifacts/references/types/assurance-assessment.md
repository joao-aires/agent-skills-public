# Assurance assessment: applicability, controls and evidence

An **assurance assessment** records a scoped security, privacy or compliance readiness judgment: what applies, which boundary and controls are in scope, what evidence exists, what gaps remain and who owns the next decision. A DPIA or other compliance judgment is recorded as an assurance assessment. It is not a certification, an audit opinion or a promise that a control operates, and it does not replace the security and privacy design that describes the controls.

| Field | Value |
| --- | --- |
| Set | Supporting record (assurance) |
| Standard | None; this reference is the shape. The obligation or framework being assessed sets the requirements. |
| Answers | Given what applies to this service, which controls are evidenced, which gaps remain and who decides? |
| Absorbs | DPIAs and other compliance judgments, control mappings, readiness reviews, evidence inventories, exceptions and residual-risk records |
| Default home | The engineering workspace or the established compliance workspace, linked to the service and control evidence |
| Status | `draft`, `assessed`, `accepted` or `superseded` |
| Written by | `run-compliance-assessment` or `run-production-readiness-review` |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). The [assurance](../assurance.md) reference owns the assurance model this record applies.

## Reader questions

A service owner, security reviewer or auditor must be able to answer:

1. Which obligation or framework applies, and why?
2. What service, data, provider and organizational boundary is in scope, for which period?
3. Which controls are assumed, designed, implemented or operating?
4. What evidence supports each control, for which population and period?
5. What gaps, exceptions or unknowns remain, with owner and next action?
6. What is explicitly outside this assessment, and what is not claimed?

## Contract

```markdown
# <Assessment title>

## Applicability and scope
Obligation/framework, service/data/provider boundary, period, exclusions and authority source.

## Controls
Requirement → control → owner → operating frequency → evidence.

## Evidence
What was inspected, at which revision/target, for which population/period, and what it establishes.

## Gaps and exceptions
Gap, impact, owner, remediation, review date and residual risk.

## Disposition
Ready, ready with limitations or blocked; named decision owner; what is not claimed.

## References
Policies, architecture, data flows, provider commitments, tickets and prior assessments.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

### Status and evidence

- The assessment moves through **draft**, **assessed**, **accepted** and **superseded**.
- Keep the design, implemented, operating and independently examined states of each control separate.
- A policy, screenshot or green dashboard does not establish operating effectiveness.
- Evidence must cover the defined population and period.
- The disposition is ready, ready with limitations or blocked. It names the decision owner and what is not claimed.

## Write it well

Establish applicability before mapping controls. State the assumptions and exclusions with the scope.

- Separate a legal obligation, a contractual commitment and an engineering safeguard.
- Prefer existing controls and project records. Do not create a parallel compliance universe.
- Link the architecture, data flows and security and privacy design rather than restating them. The assessment judges evidence against them.
- Hand engineering changes to the relevant work. Keep certification, legal advice and external submission outside the assessment unless separately authorized.

Common failures:

- a framework checklist with no service scope;
- claiming compliance without scoped evidence;
- treating a policy as an operating control;
- evidence from the wrong population or period;
- unowned gaps presented as accepted risk;
- conflating readiness with certification;
- no statement of what is not covered.

## Readiness checks

Read the assessment as a service owner and a reviewer:

- Do you know what applies, why, and what is in scope?
- Can you trace each requirement to a control, an owner and evidence?
- Does the evidence cover the stated population and period?
- Is each control's state (designed, implemented, operating, independently examined) stated rather than implied?
- Are gaps and residual risks owned, with a review date?
- Is the disposition proportionate to the evidence?
- Is the boundary of the claim explicit?

If the assessment only restates a framework checklist or claims compliance without scoped evidence, it is not an assurance assessment.

## Handoff

The remediation and decision reader needs the applicability, controls, evidence, gaps and disposition. Gaps that need engineering become tracked work; the decision owner accepts or rejects residual risk. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

```markdown
# GDPR readiness: order export feature

## Applicability and scope
GDPR applies: exports contain customer names and emails (EU tenants). Scope: export service, object storage bucket, email delivery provider. Period: 2026-11-01 to 2026-11-30. Excluded: the billing system.

## Controls
| Requirement | Control | Owner | Frequency | Evidence | State |
| --- | --- | --- | --- | --- | --- |
| Art. 32 security | Export links expire after 24h | Orders team | per export | Config at `a1b2c3d`; expiry test | implemented |
| Art. 5(1)(e) retention | Export files deleted after 7 days | Platform team | daily job | Job logs for November | operating |

## Gaps and exceptions
No processor agreement on file for the email provider. Owner: legal. Review: 2026-12-15.

## Disposition
Ready with limitations: launch for non-EU tenants only. Decision owner: head of product. Not claimed: certification or legal sign-off.
```
