# Incident record: the durable account of live impact and response

An **incident record** is the durable account of an incident: what was affected, what was observed, what was done, how recovery was verified and what remains. It is operational evidence kept live during the response. It is not a [postmortem](postmortem.md), which explains the failure pathway afterwards, and not a second ECR.

| Field | Value |
| --- | --- |
| Set | Operations record |
| Standard | The incident record of ISO/IEC 20000-1 (8.6.1) and ITIL 4 incident management: recorded, classified, prioritized by impact and urgency, resolved and closed. NIST SP 800-61 adds evidence handling for a security incident. Severity follows the project's incident policy. |
| Answers | What was the impact, what did responders do, and how do we know service recovered? |
| Absorbs | Impact assessment, severity, response roles, the response timeline, mitigation log, recovery evidence and status updates |
| Default home | The incident tool or operations workspace, or application repository `docs/operations/incidents/` when the project has neither; linked from the ECR when the incident is part of a change |
| Status | `active`, `recovered` or `closed` |
| Written by | `run-incident-response`, which opens it as the incident's work record when the response starts |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A responder, reviewer or postmortem facilitator must be able to answer:

1. What was the customer or system impact, who was affected and when?
2. What severity applied, and who had response ownership?
3. What signals, changes and observations supported the diagnosis?
4. What mitigations ran, against which target, with what result?
5. How was recovery verified independently?
6. What is still temporary, unresolved or at risk?
7. What durable repair or follow-up is linked?
8. When did it start, when was it detected and how, and when was the service mitigated and recovered?

## Contract

This record is the [work record](../../../system/references/transitions.md#the-work-record) of an incident: when it is, the route line shown in the template sits directly under its title, and every step on the route updates it.

```markdown
# INC-<id>: <Incident title>

Route: incident — run-incident-response ▸ → run-postmortem → intake
Profile: API service (backend); infrastructure; Go, Kubernetes

## Classification
Status, category, affected services or components, impact and urgency, and the severity they give under the policy.

## Impact
Customer/user impact, who was affected and from when to when (UTC).

## Response ownership
Incident lead, roles, escalation and communication cadence.

## Timeline and evidence
Timestamped observations, signals, changes, hypotheses and actions with targets/results.

## Mitigation and recovery
Actions, authority, expected effect, actual result, stop/rollback conditions and independent recovery verification.

## Current state
Recovered, mitigated, monitoring or blocked; temporary controls; next update and owner.

## Key times
Started, detected and how (alert, customer report, scan), mitigated, recovered and closed, all in UTC.

## Related work
The hotfix issue and PR, bugs and improvements raised through intake, the ECR when the incident belongs to a change, the postmortem, and runbook or SLO changes, each linked with its owner.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.

## Expertise by step
One line per route step, `- design: …`, pre-written empty by the step that opened the record and filled by that step: the subjects it searched, the skills it loaded, and any found but not loaded, with the reason.
```

### Status and evidence

- **Active** while response continues. **Recovered** when the user outcome is verified. **Closed** after follow-up is linked or explicitly dispositioned.
- A closed or recovered incident is not proof that the cause or control is resolved.
- Separate customer impact from response or ticket duration. Use absolute UTC timestamps.
- Keep the key times exact. Postmortems and trend reviews across incidents compute time to detect, mitigate and recover from them, and compare detection sources.
- Classify each statement as fact, hypothesis or unavailable information. Missing or sampled telemetry is unknown, not healthy.
- Record the target, time and result of each consequential action. Do not present a simulated or planned action as executed.
- Recovery requires the original user or business path and independent signals, not only an alert clearing.
- Keep secret values and sensitive payloads out of the record.

## Write it well

Keep the record live during the incident; it is not written only at the end. Put customer impact before response activity, so a reader sees the effect before the command log. Update the current state and the next update time whenever they change.

Link rather than copy: the [runbook](runbook.md) used, the dashboards and alerts consulted, and the ECR when the incident belongs to a change. When the response ends, the record feeds the postmortem; the postmortem cites it as its source and does not rewrite its timeline.

Common failures:

- impact buried under a command log;
- confusing response duration with customer impact;
- a timeline with no timezone or ordering;
- "mitigated" because an alert cleared;
- no independent recovery evidence;
- hypotheses presented as facts;
- secrets copied from logs;
- follow-up promised with no owner.

## Readiness checks

Read the record as the next responder or postmortem facilitator:

- Can you reconstruct the impact, decisions, actions and recovery evidence without the chat?
- Do you know what was actually verified, and through which user or business path?
- Are facts, hypotheses and unknowns separated?
- Does every consequential action have a target, time and result?
- Are the current state, temporary controls and next update clear?
- Is each follow-up linked and owned?

If a reader cannot reconstruct the response, the record is a status note, not an incident record.

## Handoff

The postmortem facilitator and repair owner need the impact, timeline, mitigation, recovery evidence, current state and follow-up. Keep the distinction between recovered service and a resolved cause or control. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

```markdown
# INC-412: Checkout errors after database failover

## Classification
Recovered. Availability; checkout API and its database. High impact, high urgency: SEV-2 under the incident policy.

## Impact
2026-11-03 14:02–14:41 UTC. About 18% of checkout attempts failed with 5xx.

## Response ownership
Lead: on-call SRE. Comms: support lead, updates every 15 minutes in #inc-412.

## Timeline and evidence
- 14:02 Alert `checkout-5xx-rate` fired. (fact)
- 14:09 Connections still target the old primary. (fact, DB connections panel)
- 14:12 Hypothesis: the connection pool did not refresh DNS after failover.
- 14:15 Restarted `deploy/checkout-api` in `checkout-prod`. Result: pods ready at 14:19.

## Mitigation and recovery
Restart per the failover runbook. Synthetic order succeeded at 14:24; 5xx rate below 0.5% from 14:31 to 14:41.

## Current state
Recovered. Temporary control: manual restart remains the only remedy. Next update: postmortem draft by 2026-11-06, owner checkout team.

## Key times
Started 14:02, detected 14:02 by alert `checkout-5xx-rate`, mitigated 14:19, recovered 14:31, closed 2026-11-06 after the postmortem.

## Related work
Postmortem PM-412, owner checkout team. Pool DNS refresh: bug CHK-881 through intake, owner checkout team.
```
