# Postmortem: durable learning from an incident

A **postmortem** is the blameless explanation of how an incident happened and the actions that reduce the chance or impact of a recurrence. It is a learning document, not a status update, a blame record or a second [incident record](incident-record.md).

| Field | Value |
| --- | --- |
| Set | Operations record |
| Standard | Blameless postmortem practice |
| Answers | Why did this incident happen, and which verified actions change the failure pathway? |
| Absorbs | Causal and contributing-factor analysis, detection and response review, lessons learned and the action list |
| Default home | The operations or documentation home, or the incident tool; linked to the source incident and the action tracker |
| Status | `draft`, `reviewed`, `accepted` or `superseded`; each action carries its own state |
| Written by | `run-postmortem` |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A future maintainer must be able to answer:

1. What happened, to whom, and how was recovery established?
2. Which trigger, contributing conditions and barriers produced the impact?
3. What did responders know and decide at the time?
4. What remains unknown or contested?
5. Which actions address the failure pathway, with what owner and verification?
6. What evidence shows the actions worked?

## Contract

```markdown
# <Incident title> — postmortem

## Summary
Impact, duration, severity, recovery and the current status of actions.

## Timeline
Timestamped facts, decisions, actions and recovery evidence; separate customer impact from response duration.

## Analysis
Trigger, contributing conditions, propagation, detection, response and recovery. Distinguish confirmed fact, hypothesis and unknown.

## What worked / what did not
Useful controls, barriers, detection and response gaps; avoid individual blame.

## Actions
Action, causal rationale, owner, target, due/review date, verification criterion and status.

## Open questions
Unresolved evidence, decisions or ownership.

## References
Incident record, evidence, runbooks, SLOs, related incidents and the action tracker.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

### Status and evidence

- The document moves through **draft**, **reviewed**, **accepted** and **superseded**.
- Action states are separate: proposed, accepted, implementing, locally validated, deployed, outcome verified, deferred or superseded. Do not close an action from ticket status.
- A postmortem may establish recovery while leaving the cause unknown. Keep unknown or disputed evidence visible.
- Do not invent a single root cause or individual accountability.
- A written action is not a controlled failure mode. Link the evidence that the control works.

## Write it well

Be blameless: explain the information and controls available to responders at the time, not individual failure. Name conditions and barriers, not people.

- Do not force a single root cause or a fixed "five whys" chain. Contributing conditions usually explain more.
- Separate confirmed impact from plausible exposure, and customer impact from response duration.
- Define each action with an observable completion criterion and a causal rationale that ties it to the pathway.
- Take the timeline from the incident record and link it. Do not rewrite it to fit the conclusion.
- Link the source incident, evidence, affected [runbooks](runbook.md) and related incidents. Actions that change the system become work items through `intake`; runbook gaps go back to the runbook.

Common failures:

- a chronological narrative with no causal analysis;
- naming an individual as the cause;
- a single root cause that hides contributing conditions;
- actions such as "be more careful" or "add a checklist" with no verification;
- closing actions from ticket status;
- rewriting the timeline to fit the conclusion;
- claiming the control works without observing it.

## Readiness checks

Read the postmortem as a future maintainer:

- Can you understand the failure pathway and the barriers that did or did not work?
- Are facts, hypotheses and unknowns separated?
- Does each action change the pathway, and does it have a verification criterion?
- Are owners and target dates real?
- Does each action state match its evidence rather than its ticket status?
- Is the tone blameless and specific?

A chronological narrative without causal analysis is not a postmortem.

## Handoff

The planning and design reader needs the causal analysis, actions, owners, verification and open questions. Link the verification evidence for each action that claims to control the failure. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

```markdown
# INC-412: Checkout errors after database failover — postmortem

## Summary
39 minutes of checkout failures (about 18% of attempts), SEV-2. Recovered by restarting the API. 1 of 2 actions deployed; none outcome-verified.

## Analysis
Trigger: planned primary failover. Contributing conditions: the connection pool cached DNS for the process lifetime; the failover drill ran in staging, where the pool had a short TTL. Detection worked (alert within 2 minutes). Unknown: why 4 pods reconnected on their own.

## Actions
| Action | Rationale | Owner | Due | Verification | Status |
| --- | --- | --- | --- | --- | --- |
| Set pool DNS TTL to 30s | Removes stale primary after failover | Checkout team | 2026-11-20 | Failover drill in production window with no 5xx rise | deployed |
| Align staging pool config with production | Drill did not represent production | Platform team | 2026-12-01 | Config diff is empty | accepted |
```
