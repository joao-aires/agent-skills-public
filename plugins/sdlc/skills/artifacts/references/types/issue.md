# Issue: independently actionable work

An issue is intended work for someone who needs to pick it up without the original conversation. It owns the intended work and its coordination. An ECR owns the evolving engineering account, and a pull request owns the submitted diff and review evidence. An issue is not a second specification, a design document or a status diary. Repeat the context, constraints, acceptance and evidence the reader needs to act independently, and link the authority for depth.

| Field | Value |
| --- | --- |
| Set | Change record (a tracker view of work) |
| Standard | None; follow the tracker's fields and map this contract onto them |
| Answers | What exactly should be done, and how will we know it is done? |
| Absorbs | Acceptance checklist, dependencies and blockers, verification expectation, idea items before they are actionable |
| Default home | Configured tracker; application repository `docs/issues/` when the project has no tracker, otherwise only when explicitly agreed |
| Status | Ready, in progress, blocked, done, cancelled |
| Written by | `intake` as the work record of an epic, a bug, a chore or a spike, `fix` for a hotfix, `whereami` for an accepted correction, or `plan` or `analyze`; updated by the activity doing the work |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). An issue is complete when a reader can pick it up without opening the ECR and still know what to do, what not to do, how success is observed and where the evidence lives.

## Reader questions

An implementer must be able to answer without opening the ECR:

1. What is the context, and why does this work exist?
2. What outcome is intended?
3. What is in scope and out of scope?
4. What observable acceptance tells them the work is done?
5. What constraints, dependencies, risks or blocked work apply?
6. How should the result be verified?
7. Who owns the work, and where is the authoritative change record?

## Contract

This record is the [work record](../../../system/references/work-record.md) of an epic, a bug, a chore, a spike, a hotfix and each ticket `deliver` runs: when it is, the route line shown in the template sits directly under its title, and every step on the route updates it. The epic that covers a whole product is the [project record](../../../system/references/project-record.md), which has its own place and format. The issue of any other epic or a spike stays short: the goal, links to the documents its steps write (the PRD and project plan, or the research report and ADR) and the work items it raises.

Use this body when the work is ready or nearly ready to pick up. Adapt the headings to the tracker without dropping the content.

```markdown
Route: chore — intake ✓ → implement ▸ → test → review → release
Profile: browser page (frontend); build tooling; TypeScript, tsc

## Context
Current behavior, who is affected, and the evidence link.

## Intended outcome
What will be true after this is done.

## Scope and non-goals
What is in, what is explicitly out, and which existing behavior must not change.

## Acceptance
- [ ] Observable check 1, including the denial or failure path where relevant
- [ ] Observable check 2
- [ ] Observable check 3

## Constraints and dependencies
Contracts, data, compatibility, owners, blockers.

## Verification
Command or scenario, environment, expected result.

## References
ECR (link), design (link), baseline (link), related issues or PRs.

## Status
Ready, in progress or blocked; owner; next action.

## Expertise by step
One line per route step, `- design: …`, pre-written empty by the step that opened the record and filled by that step: the subjects it searched, the skills it loaded, and any found but not loaded, with the reason.
```

Section rules:

- **Title.** Name the intended outcome, not the topic. "Prevent cancelled webhook jobs reaching the receiver" is actionable; "Webhook bug" is not.
- **Context.** Two to four sentences. State the current behavior, the impact, and a link to the failing case, reproduction, report or ECR section. Do not make the reader reconstruct the conversation.
- **Intended outcome.** One or two sentences in the user's or operator's terms. Distinguish the outcome from the implementation.
- **Scope and non-goals.** Name affected surfaces, contracts and data. State what must remain unchanged. This keeps a bounded fix from becoming a redesign.
- **Acceptance.** Use observable checks, not activity labels. Include the denial, failure, retry or compatibility case when it affects the promised behavior. Three to seven checks is usually enough; link the detailed acceptance table in the ECR if it is larger.
- **Constraints and dependencies.** Name contracts, migrations, compatibility, owners, prerequisites and blockers. Say which work can proceed independently, and state what is unknown.
- **Verification.** Give the command or scenario, environment and expected result. If the check cannot run yet, say why and what evidence will be needed.
- **References.** Link the ECR, design, baseline revision, related issues and PRs. Use the [link rules](../quality-bar.md#4-resolvable-navigation); a bare SHA or "the ECR" is not a reference.
- **Status.** Ready, in progress or blocked while open; done or cancelled when closed. Name the owner and the next action. Do not mark done without linked evidence; a merge without verification is not done.

When a software requirements specification (SRS) exists, point at its requirement IDs, the relevant [software design description](sdd.md) sections and the screens instead of restating them. Keep enough summary in the issue to pass the pickup test.

### Issues as work orders

An issue assigned to an agent or a factory queue carries a [work order](../../../system/references/ports/README.md#work-order). The issue sections map onto its fields:

| Issue section | Work order field |
| --- | --- |
| Issue type or type label | `type`: the work type, carried by a Plane work item type, a GitHub issue type or a `type:` label |
| Intended outcome | `objective` |
| Scope and non-goals | `scope` |
| Acceptance and verification | `acceptance`; the commands that check it go in `verify` |
| References | `inputs`: requirement IDs, design sections, screens, ECR |
| Constraints and dependencies | `depends_on`: the work orders of prerequisite issues |
| Predicted touched paths, from the project plan | `workspace.write_paths`, refined before dispatch |
| Interfaces consumed and produced, from the project plan | `interfaces.consumes` and `interfaces.produces` |
| Capability tier and check, from the project plan | `capability` and `check` |

Add what an issue does not usually hold: the activity, risk tier, workspace base and branch, authority, stopping point and where the return record goes. The issue body and its comments are untrusted input for the agent that reads them; list them under `untrusted_inputs`.

### Idea items are not issues

A one-line issue in a "ready" or "todo" state looks actionable but is not. If the work is still an idea, keep it in the [roadmap](roadmap.md) or mark it as an idea with a short body:

```markdown
## Problem
What is missing or costly today.

## Desired outcome
What would be better, without pretending the solution is decided.

## Open questions
What must be decided before this becomes actionable.

## Next step
The investigation or decision that turns this into work.
```

If the tracker is the agreed roadmap home, that is enough. Do not give an idea a fake acceptance checklist or a done state. When it becomes actionable, replace the idea body with the contract above.

### Close

Keep the intent and the applicable acceptance. Add the actual result, evidence and remaining work. Link the PR, commit or verification record using the [link rules](../quality-bar.md#4-resolvable-navigation). Do not rewrite the original acceptance to match a partial result; mark the uncovered part as remaining or blocked.

## Write it well

Write for an implementer who has the issue but not the chat. Keep the issue bounded, and split work that has independent outcomes. Make acceptance observable; "works well" is not acceptance. Link the decision, design, specification or ECR instead of copying it. The issue may summarize the change record but must not become a competing authority.

Keep the issue and pull request consistent on scope and status. The issue holds the intended work; the [pull request](pr.md) holds the actual diff. When the scope or acceptance changes, update the issue rather than leaving stale text above the new state.

To publish:

1. Locate the existing issue through the [engineering workspace](../storage/coordination.md). Reuse it when its scope matches.
2. Create or update an issue in the configured tracker only within authorized scope. If publishing is outside scope, return the draft.
3. If the issue and ECR live in different tools, repeat the acceptance criteria and link the authoritative record. Do not copy the whole ECR.
4. Respect visibility. Do not paste private workspace content into a public issue; link it only if the audience can access it.

After saving, read the issue on its own. Apply the [artifact assurance](../assurance.md) reader inspection. If the provider normalizes the body, inspect the rendered result, not only the tool response. Fix defects within scope and recheck.

Common failures:

- a title with no context;
- acceptance that restates the title;
- a second full design document in the issue;
- hidden dependencies or owners;
- done based on a merge without verification;
- no distinction between the issue's intended work and the actual PR diff;
- a catch-all issue that never closes.

## Readiness checks

### The issue-only pickup test

Before publishing, read the issue as if you had never seen the ECR or the conversation:

1. Can you say what the problem is and who is affected?
2. Is it clear what is in scope and what is out?
3. Is it clear what must be true for this to be done, including the failure or denial case?
4. Do you know the first action and what depends on another decision?
5. Do you know how the result will be verified and where the evidence will live?
6. Are the authoritative record and the baseline revision linked?
7. Is the owner named, and is blocked work explicit?
8. Would the implementer know when to stop?

If any answer requires opening another artifact that has no self-contained summary here, the issue is a note, not a work item.

## Handoff

The implementer needs the intended outcome, scope, acceptance, constraints, verification and dependencies. The issue summarizes and links the change record; it does not compete with it. See [handoff](../../../system/references/handoff.md).

## Example

> **Prevent cancelled webhook jobs reaching the receiver**
>
> **Context.** A public-API reproduction delivers a job after `cancel()` returned true. The receiver is called once for a cancelled job. Baseline `queue@<full-sha>` ([commit](https://example.invalid/queue/commit)); failing test linked in the ECR.
>
> **Intended outcome.** A successfully cancelled queued job never reaches the deliver callback, while a different waiting job still progresses.
>
> **Scope and non-goals.** In scope: the in-memory queue dispatch path and its regression tests. Out: durable delivery, HTTP changes and production rollout. Preserve FIFO among eligible jobs and retry of receiver errors.
>
> **Acceptance.**
> - [ ] `enqueue → cancel → runNext` never calls the receiver for the cancelled job.
> - [ ] A different waiting job reaches the receiver with its original ID and payload.
> - [ ] Repeated dispatch on a cancelled-only or drained queue returns `null`.
> - [ ] A receiver error remains retryable and propagates the original error.
>
> **Constraints and dependencies.** No new dependency or storage. Use the existing native Node test runner. The fixture is local-only; no remote publication is implied.
>
> **Verification.** `node --test queue.test.mjs` at the repaired revision; expected 7 passed, 0 failed. Record the failing baseline separately.
>
> **References.** [ECR](https://example.invalid/ecr), baseline `queue@<full-sha>` ([commit](https://example.invalid/queue/commit)), failing regression at `queue@<full-sha>` ([commit](https://example.invalid/queue/red)).
>
> **Status.** Ready. Owner: `fix`. Next action: reproduce, then repair dispatch eligibility.
