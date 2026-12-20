# Incident record: the durable account of live impact and response

An **incident record** is the durable account of an incident: what was affected, what was observed, what was done, how recovery was verified and what remains. It is operational evidence kept live during the response. It is not a [postmortem](postmortem.md), which explains the failure pathway afterwards, and not a second ECR.

| Field | Value |
| --- | --- |
| Set | Operations record |
| Standard | None; this reference is the shape. Severity follows the project's incident policy. |
| Answers | What was the impact, what did responders do, and how do we know service recovered? |
| Absorbs | Impact assessment, severity, response roles, the response timeline, mitigation log, recovery evidence and status updates |
| Default home | The incident tool or operations workspace, or application repository `docs/operations/incidents/` when the project has neither; linked from the ECR when the incident is part of a change |
| Status | `active`, `recovered` or `closed` |
| Written by | `run-incident-response` |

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

## Contract

This record is the [work record](../../../system/references/transitions.md#the-work-record) of an incident: when it is, the route line shown in the template sits directly under its title, and every step on the route updates it.

```markdown
# <Incident title>

Route: incident — run-incident-response ▸ → run-postmortem
Situation: API service (backend); infrastructure; Go, Kubernetes

## Impact and severity
Customer/user impact, affected services, start/end (UTC), severity and policy source.

## Response ownership
Incident lead, roles, escalation and communication cadence.

## Timeline and evidence
Timestamped observations, signals, changes, hypotheses and actions with targets/results.

## Mitigation and recovery
Actions, authority, expected effect, actual result, stop/rollback conditions and independent recovery verification.

## Current state
Recovered, mitigated, monitoring or blocked; temporary controls; next update and owner.

## Follow-up
Durable repair, postmortem, runbook/SLO changes and links.

## Sources and expertise
One row per section above: the skill or source consulted, or "not applicable" and why.

## Expertise by step
One line per step: the subjects it searched, the skills it loaded, and any found but not loaded, with the reason.
```

### Status and evidence

- **Active** while response continues. **Recovered** when the user outcome is verified. **Closed** after follow-up is linked or explicitly dispositioned.
- A closed or recovered incident is not proof that the cause or control is resolved.
- Separate customer impact from response or ticket duration. Use absolute UTC timestamps.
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

## Impact and severity
2026-11-03 14:02–14:41 UTC. About 18% of checkout attempts failed with 5xx. SEV-2 under the incident policy.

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

## Follow-up
Postmortem PM-412; pool DNS refresh fix tracked in CHK-881.
```
