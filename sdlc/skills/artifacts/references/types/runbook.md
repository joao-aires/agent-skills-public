# Runbook: operating a known failure or task

A **runbook** is a procedure an operator follows when a known condition occurs or a repeatable operational task is due. It must be usable under pressure and shorten the time to a supported action whose result can be verified. It is not a design document, a release note, an incident record or a general operations essay.

| Field | Value |
| --- | --- |
| Set | Operations record |
| Standard | None; this reference is the shape |
| Answers | What does an operator do when this condition occurs or this task is due, and how do they know it worked? |
| Absorbs | Alert response, rollback and recovery procedures, restore and cutover steps, escalation paths and exercise evidence for the procedure |
| Default home | An operations repository such as `ops/<application>/runbooks/`; the application repository's `docs/operations/` when the team keeps operations knowledge with the code |
| Status | `draft`, `active` or `retired` |
| Written by | `release` when operating behavior changes; `run-operations-review` and `run-incident-response` keep it current |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

An operator who was not in the conversation must be able to answer:

1. What condition or task does this runbook cover, how do I recognize it, and what is the current impact?
2. Is this the right runbook, and when does it not apply?
3. What access, tools and prerequisites do I need before I start?
4. What do I inspect first, and what does each result mean?
5. What action do I take, against which target, in what order, and what should I observe?
6. When do I stop, roll back or escalate?
7. How do I verify recovery independently of the action succeeding?
8. What remains temporary, what follow-up is required, and where are the evidence, owner and related design or decision?

## Contract

```markdown
# <Condition or task>

## Trigger and impact
The observable condition, affected users or systems, and the severity/urgency boundary.

## Prerequisites
Access, tools, environment, approvals and safety conditions.

## Diagnosis
What to inspect, expected signals, and how each result changes the next action.

## Mitigation
Ordered actions, with the safe abort/rollback point and expected effect.

## Verification
How to confirm recovery or completion, including the observable signal and target.

## Escalation
When to stop, who to contact, and what evidence to preserve.

## Follow-up
Related incident, postmortem, decision, SLO, or preventive work.

## References
Architecture view, SLO, dashboard, alert, source revision and evidence.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Section rules:

- **Trigger and impact.** Start with the observable condition, not the tool or service name. State the impact, the scope and non-applicability, and the boundary at which the operator escalates.
- **Prerequisites.** Name access, permissions, environment and safety conditions. Keep secrets and sensitive values in the approved secret store, never in the runbook.
- **Diagnosis.** Explain what to inspect and how to interpret it. A command without an interpretation is not a diagnostic.
- **Mitigation.** Use ordered steps. Beside each consequential action, state the exact target, the expected effect, the abort or rollback point and what the operator should observe.
- **Verification.** Define the observable signal that means recovered, not merely "command succeeded."
- **Escalation.** Include the trigger, owner or role and the evidence to preserve. Do not invent contact details.
- **References.** Link the architecture view, SLO, alert, dashboard, source revision and incident record using the [link rules](../quality-bar.md#4-resolvable-navigation). Do not copy those authorities into the runbook.

### Maturity and evidence

- **Draft** means the procedure is proposed or untested. Say so.
- **Active** means the owner has accepted it and it is discoverable from the operations index. It may still have untested branches; name them.
- **Retired** means it must not be used; link the replacement.

Record the last exercise date and the known gaps. A successful command, a green dashboard or a stored runbook does not establish that the procedure works under the real failure. Record what was actually exercised, in which environment and revision, and what remains untested. Do not present an unexercised procedure as verified.

## Write it well

Choose the mode before writing. One request may combine modes, for example rewriting a procedure and then exercising its changed branches. Read the mode against the requested stopping point rather than expanding into an incident response or a release.

- **Author.** Establish the service, trigger, observable impact and operating owner from the alert, architecture, signal, incident and prior procedure evidence. Write the diagnostic path, then the actions with their targets, effects and stop conditions, then escalation and follow-up. Publish to the operations home and mark the status, naming the branches not yet exercised.
- **Exercise.** Select the branches that can run safely in an environment that represents them without touching production or sending real external effects. Run the procedure as written, including the diagnostic interpretation, not only the commands. Record the date, environment, target revision, branch, observed result and any point where the procedure was ambiguous or wrong. Update the procedure and its exercise evidence in the same change. A local or simulated exercise does not establish production recovery.
- **Audit.** Check the trigger identity, impact, links, owners and prerequisites against the current system. Check that each branch leads to a decision, a safe action and a verification step, and that recovery is verified through a user or system path. Return precise gaps and the resulting status. Do not silently refresh a stale signal or invent an owner, dashboard, host or contact.

Structure and conventions:

- Explain what each check establishes, so the responder notices when the evidence does not fit.
- Use ordered steps only where order matters; otherwise use branching choices.
- Name the exact environment, target, command or console, and put the expected result beside the action.
- State the point of no return and the rollback.
- Give each failure mode its own procedure unless the response is genuinely the same.

Read [runbook procedures](runbook-procedures.md) when authoring a non-trivial procedure or auditing an existing one. It covers the procedure template, diagnostic query quality, mutation safety and the dimension-by-dimension audit.

When another activity needs a procedure, that activity owns its outcome and this reference owns the artifact. Do not turn a design, release or incident request into an unbounded runbook programme.

| Context | What the runbook work contributes |
| --- | --- |
| [Design](../../../design/SKILL.md) | The operating, rollback and recovery procedure the proposed design implies; it stays `draft` until implemented. |
| [Release](../../../release/SKILL.md) | The updated deployment, rollback or recovery procedure, with the changed path exercised before readiness is claimed. |
| [Run incident response](../../../run-incident-response/SKILL.md) | After stabilization, the procedure actually used and the branch that failed under pressure. |
| Recovery design | The restore, cutover and return-to-normal procedure with independent recovery evidence; continuity design stays in [reliability and disaster recovery](../../../software-architecture/references/reliability-disaster-recovery.md). |
| [Run operations review](../../../run-operations-review/SKILL.md) | An audit of ownership, staleness, exercise coverage and retired procedures. |

Keep the runbook current as the system changes:

| Change | Update |
| --- | --- |
| New failure mode or alert | Add or update the runbook and link the alert |
| Changed recovery, rollback or escalation | Update the procedure and verification |
| Boundary, dependency or deployment change | Recheck diagnosis, prerequisites and references |
| Incident or exercise | Record the observed gap, update the runbook and link the postmortem |
| Runbook retired | Mark retired and link the replacement |

Common failures:

- a template with no real diagnostic knowledge;
- "check the dashboard" without saying what to look for;
- commands with no target or expected result;
- no stop, abort or escalation condition;
- verification that repeats the mitigation rather than proving recovery;
- stale signal identities, links or owners;
- secret values or sensitive payloads in examples;
- one runbook that tries to cover unrelated failures;
- an exercise that runs the happy path only and leaves the branches unexamined;
- an audit that updates prose without checking the live signal or owner.

## Readiness checks

Read the runbook as the on-call operator paged at night:

- Can the operator recognize the condition and impact and choose the first check without opening a design document?
- Does each diagnostic branch lead to a next decision?
- Does each consequential action name its target, expected result and stop or rollback condition?
- Can recovery be verified independently of the mitigation?
- Is escalation reachable and owned, with real contacts or a named gap rather than invented ones?
- Do commands, paths, dashboards, SLOs and hosts match the actual system, with unknowns marked as gaps?
- Are the last exercise and the untested branches recorded, and does the status match what was established?
- For an exercise or audit, is the evidence from the stated environment and revision?

If the operator cannot find the condition, first diagnostic, safe action, verification and escalation, the document is a note, not a runbook.

## Handoff

The next responder needs the trigger, prerequisites, diagnosis, mitigation, verification, escalation and follow-up. Record the last exercise and the unresolved branches so nobody mistakes an untested step for a known procedure. When handing to design, release, incident response, recovery or an operations review, state which mode was performed and what remains for that activity. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Checkout API returns 5xx after a database failover

## Trigger and impact
Alert `checkout-5xx-rate` above 2% for 5 minutes after a primary database failover. Customers cannot complete orders. Escalate if the rate exceeds 20% or lasts over 30 minutes.

## Prerequisites
Read access to the production dashboard and `kubectl` access to namespace `checkout-prod` through the on-call role.

## Diagnosis
1. Open the "Checkout / DB connections" panel. Healthy: connections move to the new primary within 5 minutes of failover. If they still target the old host, go to Mitigation step 1.
2. If connections are healthy and errors continue, this runbook does not apply. Escalate.

## Mitigation
1. Run `kubectl -n checkout-prod rollout restart deploy/checkout-api`. Expected: pods restart and reconnect within 3 minutes. Stop and escalate if fewer than half the pods become ready.

## Verification
A synthetic order on the public checkout path succeeds, and the 5xx rate stays below 0.5% for 10 minutes.

## Escalation
Page the database on-call role. Preserve the failover event ID and the connection panel for the incident window.

## Follow-up
Link the incident record. Status: active. Last exercised in staging on 2026-10-02; the partial-restart branch is untested.
```
