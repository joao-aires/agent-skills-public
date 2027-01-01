---
name: run-incident-response
description: >-
  Coordinates an active incident to a supported mitigation and recovery. Use when a service is
  down or degraded, alerts fire, errors spike or an SLO burns.
metadata:
  kind: activity
  domain: operations
  phase: maintenance
  scope: generic
  invocation: both
  version: '1.0'
---

# Run incident response

Reduce current user harm and preserve enough evidence to make the next decision, and stop at a supported mitigation or an explicit handoff.

Read [system](../system/SKILL.md) for scope and stopping point. Use the [incident record contract](../artifacts/references/types/incident-record.md) for the durable record. For writing the artifact this activity produces, read [incident record reference](../artifacts/references/types/incident-record.md) for structure, conventions and review.

**Signals.** Incident response processes operational events: alerts, SLO burn, error spikes and outages. The incident follows its own route; once the service is stable, its follow-ups become a hotfix, a bug or an improvement through `intake`. The [signals table](../system/references/work-types.md#signals-that-start-maintenance-work) owns the mapping.

Establish what is failing now, who is affected, and which parts still work. Compare that impact with available signals so an old alert or a broken telemetry path does not define the incident by itself.

Run stabilization and investigation together. Choose a mitigation for the effect it is expected to have, observe whether that effect occurred, and revise the hypothesis when it did not. Record the target, time and result so another responder can understand what changed. Do not delay a supported mitigation to finish a perfect diagnosis.

## At a glance

- **First:** open the incident record, before looking for the cause; only a mitigation that is ready to run goes before it. It is a file, created now in its [home](../artifacts/references/homes.md), by default `docs/operations/incidents/`, and what the report says is enough to start it. It is the incident's [work record](../system/references/work-record.md), so it starts with the line `Route: incident — run-incident-response ▸ → run-postmortem → intake`, then the `Profile:` line and the empty `## Expertise by step` lines, as [intake](../intake/SKILL.md) writes them. Confirm in it what is failing now and who is affected, and keep it live. Then run the [expertise search](../system/references/composition.md#search-expertise-per-section) with these subjects: the affected service's stack, its platform and its observability. Show the list and load what applies.
- **Produces:** the [incident record](../artifacts/references/types/incident-record.md): classification, timeline, action ledger, recovery verification, key times and related work, ready for the postmortem.
- **Stops at:** a supported mitigation with recovery verified, or an explicit handoff, such as a question only the user can answer, with the incident record up to date and its path shown. The durable repair is not part of it.
- **Next:** Load the `run-postmortem` skill. A repair that must ship before the usual route is a hotfix and starts at the `fix` skill; other follow-up work goes to the `intake` skill. Link each from the incident record.

## Response authority

- **Live interactive response:** establish impact, current state and response ownership promptly. Ask only questions needed for the next decision; investigate available sources meanwhile.
- **Authorized unattended response:** execute only mitigations explicitly allowed by the incident or job policy. Missing authority becomes a concrete handoff; never treat an old alert as a new incident without current impact evidence.

This activity is for active impact. A readiness exercise, procedure rehearsal or recurring signal review belongs to the owners in the boundary table. Stop and hand off rather than presenting simulated actions as live operations.

## Boundaries

| Request | Owner |
| --- | --- |
| Is this service ready to depend on? | [run-production-readiness-review](../run-production-readiness-review/SKILL.md) |
| Author, exercise or audit a procedure or runbook | [runbook reference](../artifacts/references/types/runbook.md) |
| Controlled failure experiment or game day | [testing-resilience](../testing-resilience/SKILL.md) |
| Recovery design, RTO/RPO, failover and failback | [software-architecture continuity and DR](../software-architecture/references/reliability-disaster-recovery.md) |
| Durable source repair | [fix](../fix/SKILL.md) on the bug or hotfix route, or `implement` for an improvement raised through `intake` |
| Learning and action follow-up | [run-postmortem](../run-postmortem/SKILL.md) |
| Recurring operational drift | [run-operations-review](../run-operations-review/SKILL.md) |
| Credential or vulnerability operations | [run-security-maintenance](../run-security-maintenance/SKILL.md) |

Consult [references/response-guide.md](references/response-guide.md) for deeper implementation details when needed.

## Response loop

1. Read the exact alert/ticket/context and its UTC window. Also recheck a window ending now. Corroborate customer/business outcomes and telemetry health. Identify scope, trend and evidence of unaffected segments.
2. Apply local severity/major-incident criteria and name an incident lead. Separate operations, investigation, communication and timeline roles as staffing permits. Explicit role ownership matters more than titles.
3. Select the quickest defensible reversible mitigation: rollback/config revert, flag, load control, failover, compatible scale change or scoped maintenance. Preserve volatile evidence first when practical without materially delaying restoration.
4. Record hypothesis, expected effect, actual target, action authority, stop/rollback condition and UTC execution/result. Avoid conflicting simultaneous changes. Re-evaluate when impact grows or actions fail.
5. Investigate: align changes in code/config/platform/credentials/data/load with onset. Inspect diffs and scope. Compare working/failing variants. Test the strongest hypotheses with discriminating evidence. A recent change is not causal proof.
6. Escalate ownership/access/provider boundaries with facts, scope, window, actions/results and specific assistance needed. Keep impact updates on the local cadence and immediately on material changes. Use an absolute next-update time rather than an unsupported fix ETA.
7. Verify recovery through the original user/business path and independent signals, including served version/cache/async completion. Observe stability and track temporary controls.
8. Handover or close: current impact, timeline, proven/unknown cause, rejected hypotheses, pending jobs/controls, next action and owner. Feed evidence to postmortem facilitation after stabilization.

## Carry a durable repair forward

When a source repair is warranted, hand off the intended behavior, observed failure, affected scope, supporting signals and verification targets. Use available engineering defect-repair expertise for reproduction, design, implementation and regression checks within its authorized scope. The repair itself is not part of this activity. Keep incident mitigation, live recovery verification and communications with the incident response. Link the durable repair and its evidence from the incident record.

## Evidence discipline

Classify fact, hypothesis and unavailable information. Missing/sampled telemetry is unknown, not healthy. Compare numerator and denominator semantics before interpreting error/availability. Include silent failure, authentication/expiry, routing/cache and event-subscription changes in the investigation. Avoid overfitting everything to deployments.

## Stopping point

Deliver impact/severity with policy source, response ownership, current status, timestamped evidence/action ledger, recovery verification or explicit blocker, next update and handover. Report a temporary mitigation as such and retain required follow-up work. Do not claim that a mitigation or recovery proves a durable fix. Once the service is stable, [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the incident record and where it lives, and ask whether to continue to the next activity, such as `run-postmortem` or a durable repair, or change the record.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Operations platform.** For the cloud, cluster and pipeline mechanics of the affected service, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
