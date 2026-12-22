---
name: run-production-readiness-review
description: >-
  Decides whether a service is ready for a launch or change: SLOs, observability, security,
  capacity, recovery and on-call. Use before a launch or for "is this production ready?".
metadata:
  kind: activity
  domain: operations
  phase: deployment
  scope: generic
  invocation: both
user-invocable: true
---

# Run production readiness review

Assess whether named consumers can depend on a service for a bounded launch, change or resumption, and stop at a readiness decision with its evidence and gaps.

Read [system](../system/SKILL.md) for scope and stopping point. Readiness is a claim that named consumers can depend on a named service for a bounded launch, change or resumption. Establish the service or capability, consumers and traffic population, environment, launch mode and requested decision before assessing anything. A new internal service, a public launch, a migration or cutover and a material change to an existing service carry different promises. Assess the actual commitment rather than a universal maturity score.

This activity answers "is this service ready to be depended on?" It does not answer "may we perform this release?" or "is this SaaS offering ready for this customer cohort?".

## At a glance

- **First:** name the service and the requested decision as the focus and the assessment you will write, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) with these subjects: the service's stack, its target platform, reliability and observability, and customer or commercial commitments when a cohort is involved. Show the list and load what applies.
- **Produces:** an [assurance assessment](../artifacts/references/types/assurance-assessment.md) with a disposition: ready, ready with accepted limits, or not yet ready.
- **Stops at:** the verdict with its evidence, gaps and owners. It is not certification, owner approval or permission to deploy.
- **Next:** Load the `intake` skill for gaps that need work. Suggest `/release` to the user when the verdict supports the release.

## Separate the readiness questions

| Question | Owner |
| --- | --- |
| May we perform this release, deployment or recovery action? | [release](../release/SKILL.md) |
| Is this service ready to be depended on by these consumers, in this environment, for this launch? | production readiness |
| Is this SaaS offering ready for this cohort and its commercial commitments? | SaaS readiness expertise (see Composition) |

When more than one applies, production readiness supplies the engineering and operating evidence, SaaS readiness expertise evaluates the customer and commercial promise, and [release](../release/SKILL.md) performs an authorized action. None of them grants authority held by another.

## Establish the readiness claim

Identify:

- the service or capability and the journeys consumers depend on;
- cohort, segments or traffic population, and expected demand;
- target environments, regions, tenants and provider boundaries;
- launch mode: new service, expansion, migration or cutover, material change, or resumption after an incident;
- accepted requirements, SLOs, recovery objectives, support commitments, data classification and open risks;
- the requested decision and its decision owner.

Read accepted requirements, design, threat model, test evidence, runbooks and prior incidents. Reuse existing records rather than re-deriving accepted product decisions. State what would make the answer no before collecting evidence. Otherwise a checklist tends to confirm the launch.

## Trace each promise to evidence

| Area | Readiness question | Useful composition |
| --- | --- | --- |
| Reliability and SLOs | Do the accepted journeys have outcome-based indicators, targets, windows and an error-budget policy, and is there evidence they are measured? | [reliability design](../software-architecture/references/reliability.md), [software-architecture observability](../software-architecture/references/observability-and-monitoring.md) |
| Observability and alerts | Can an operator detect, localize and confirm recovery of the likely failures, with routed alerts, no-data behavior, queries and runbook links? | [software-architecture observability](../software-architecture/references/observability-and-monitoring.md) |
| Security and authority | Do authentication, authorization, tenant/data isolation, secret handling, least privilege, administrative/break-glass access and supply-chain controls hold in the target? | security expertise, [run-compliance-assessment](../run-compliance-assessment/SKILL.md) for obligations |
| Capacity and failure behavior | Does measured or modeled demand fit headroom, quotas and dependency limits, and is degradation bounded under saturation, dependency failure and rollout surge? | [analyze-capacity-cost](../analyze-capacity-cost/SKILL.md), [testing-resilience](../testing-resilience/SKILL.md) |
| Recovery and rollback | Is application rollback separate from data recovery, and have restore, failover and roll-forward paths been exercised against the accepted RPO/RTO? | [continuity/DR design](../software-architecture/references/reliability-disaster-recovery.md) and [runbook reference](../artifacts/references/types/runbook.md), reliability/DR expertise, [release](../release/SKILL.md) |
| Runbooks, on-call and support | Can a responder detect, escalate, mitigate, verify recovery and reach the support path, and is ownership current for this cohort and environment? | [runbook reference](../artifacts/references/types/runbook.md), [run-incident-response](../run-incident-response/SKILL.md) |
| Limits and open risks | Which limitations are accepted, by whom, for how long, and what remains outside the claim? | [assurance assessment](../artifacts/references/types/assurance-assessment.md) |

Use [readiness evidence](references/readiness-evidence.md) as a prompt for each area, not as a scorecard.

Match evidence to the claim. A declared control, manifest, architecture diagram, passing pipeline, green dashboard or successful backup job establishes only its own boundary. Distinguish designed, implemented, exercised and observed in the target. An existing service needs observation over a stated window and population. A launch can rely on staging, load, fault and recovery exercises for bounded claims when the environment and limits are named. Missing access or evidence is unknown, not a pass.

Check both success and denial/failure paths where consumers depend on them. One tenant, one replica, one region or one dependency version establishes only that scope. A recent change is a correlation, not proof of the cause or the remedy.

## Make gaps actionable

Classify each material gap before choosing the next action:

| Gap | Distinction to preserve |
| --- | --- |
| Defect | Behavior falls short of an accepted constraint. |
| Unresolved consequential decision | The authorized owner has not settled a choice; proposed risk acceptance remains proposed. |
| Missing execution or access | The relevant outcome remains unverified. |
| Accepted limit | A named owner accepts a specific consequence until a stated review condition or expiry. |

Prioritize by impact and likelihood, exposure and recovery, rather than the number of checked boxes. Give one disposition relative to the next bounded action:

- ready to be depended on for the stated scope;
- ready with explicitly accepted limits;
- not yet ready by evidence.

State blockers, decision ownership, excluded populations and the condition that would change the verdict. Readiness is an evidence-backed assessment, not certification, owner approval or permission to deploy.

## Record and hand off

Use the [assurance assessment contract](../artifacts/references/types/assurance-assessment.md) for a durable scoped judgment: applicability and scope, criteria or controls, evidence, gaps and disposition. Reuse an existing launch review or operations-readiness record and preserve those fields. Do not create a parallel artifact type. Read [assurance assessment reference](../artifacts/references/types/assurance-assessment.md) for the writing conventions of that record.

Keep readiness evidence distinct from release authorization. Update an SLO, runbook, alert or release note only through its owning artifact and authority. Do not relax a target, mute an alert or waive a finding to make the verdict pass. Hand remediation to the owning activity and re-assess after a material change, incident, scale or provider change.

## Stopping point

Report the verdict, scope, evidence inspected at its revision/target/window, material gaps and owners, accepted limits, what is not claimed and the next action. State inspected, exercised and observed states separately. Then [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show where the assessment lives, and ask whether to continue to the next activity or change the assessment.

## Boundaries

- Use [release](../release/SKILL.md) for the authorized release, deployment or recovery action; this activity does not grant it.
- Use [continuity/DR design](../software-architecture/references/reliability-disaster-recovery.md) and the [runbook reference](../artifacts/references/types/runbook.md) for recovery evidence; an active outage belongs to [run-incident-response](../run-incident-response/SKILL.md).
- Use [analyze-capacity-cost](../analyze-capacity-cost/SKILL.md), [testing-resilience](../testing-resilience/SKILL.md), [observability](../software-architecture/references/observability-and-monitoring.md) and [test](../test/SKILL.md) for the evidence each owns.
- Use [run-compliance-assessment](../run-compliance-assessment/SKILL.md) for legal or contractual obligations.

These are supports, not prerequisites. Do not invent provider behavior or turn an unavailable specialist into a pass.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For customer, tenant and commercial readiness commitments, use installed SaaS readiness expertise when it is available.
- **Operations platform.** For the target platform's rollout, scaling and recovery mechanics, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
