# Proportion: scale the work to the project

This reference covers how much work a request deserves: how deep to go for this project, how much solution to add, and how to record a shortcut taken on purpose. Read it when you set the depth of a step, before you add a feature, abstraction, dependency or layer, and when you decide to defer something.

## Scale the activity to the project

The work type's route sets which activities run and how deep; do not invoke every activity for every change. Once `intake` has stated the route, follow it, and change it only by saying so. Inside the route, let the requested outcome, existing decisions and the actual repository decide the depth. Interviews, specs, full design ceremonies and parallel orchestration are choices, not prerequisites.

- A small fix needs a reproduction, a focused repair and observed verification, not a product study or a ticket graph. It can move directly from reproduction to repair and verification.
- A routine change, such as a chore, goes from `intake` straight to implementation.
- A new product needs enough outcome, feasibility, requirements and design evidence before irreversible commitments.
- An existing feature reuses accepted product, architecture and operating decisions; reopen only the affected ones.
- A subsystemic architecture change earns diagrams and an RFC. A styling fix should explain why they do not apply rather than fabricate them.
- Keep specs proportionate to the feature instead of producing an exhaustive story catalogue.
- A small fix may hand off in one paragraph with a revision and a test result. A boundary-changing design needs a decision, linked artifacts, a seam and validation evidence. The test of a [handoff](handoff.md) is whether the next reader can act, not whether a template was filled.

### Trackers and documents

- A tracker is optional. Use the agreed conversation, a local spec or a plan as scope.
- Use the [work record](work-record.md) the route names, such as the ECR for a feature or the issue for a bug, as the coordination artifact for a change; other issues and PRs are audience views, not second authorities.
- Use the artifact system for type, contract, home and evidence. Resolve repository homes with the artifact home map.
- Do not create a ticket, PRD, RFC or ADR merely to fill a field.
- Keep durable project knowledge with its owner and update affected documents when their meaning changes.
- A request for an implementation breakdown stops at the breakdown. A request for a ticket uses the issue contract.

### Implementation and contribution

- Use [Git contributions](../../git-contributions/SKILL.md) for feature isolation, commits and concise PRs. An implementation objective uses its existing feature worktree or creates one.
- Keep source, tests and docs together; preserve unrelated edits.
- Explicit implementation includes creating the requested code, checks and commits within that flow, not only suggesting commands.
- If writing or refactoring is not requested, return findings or design instead.
- A conventional PR is a projection for reviewers, not a second ECR.

### New and existing projects

- For a new application, follow the [greenfield foundation path](work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline); `setup` covers technical foundations.
- For an existing project, preserve the established layout, stack, identity, UI and operating constraints. Identify the affected boundary and update only that part.
- A named stack or starter kit does not supply missing product or design decisions.
- Keep docs discoverable: `setup` establishes the artifact home map; implementation reads it and updates it when a type, home or owner changes.

### UI, backend and operations depth

- For substantive UI work, establish interaction behavior and visual direction before dependent implementation; map affected routes, dialogs and shared patterns; verify coverage afterward.
- For backend work, establish actor authority, invariants, state and failure, and public contracts before propagating code.
- For operations, use the affected journey to choose depth: authority, bounded calls and retries, diagnosable failure and recovery come before adding a monitoring platform.
- Ordinary copy, token or minor configuration edits need proportionate checks, not a full design ceremony.

## Add the least solution

Use this when the solution is open and you are about to add surface: a feature, abstraction, dependency, configuration or layer. It is a decision aid, not a veto: when the user asks for a spike, exploration, rewrite or a deliberately larger change, name the tradeoff and proceed.

Start at the first rung that could hold:

1. Does this need to exist?
2. Can you reuse existing code, the standard library, a platform feature or an installed dependency?
3. Can you delete the stale path instead?
4. Can you simplify to one line, value, interface or branch?
5. Only then add the smallest correct change.

In planning and requirements the first rungs decide whether the work should exist; in design they constrain the option set; in implementation and repair they constrain the diff.

The smallest correct change still includes trust-boundary validation, error paths, accessibility, compatibility and the evidence for the claim. Record the rung only when the choice is consequential. Be lazy about the solution, never about the reading.

## Record a deliberate shortcut

Use this when work deliberately takes a shortcut that is safe now but should be revisited. The aim is to keep "later" from becoming "never" without turning every ordinary reversible choice into process.

### Mark the shortcut

Put a `shortcut:` comment at the place the shortcut lives, in the comment syntax the file uses. Make it self-contained enough to survive without the conversation:

```python
# shortcut: cache permissions per process; revisit when the API runs more than one replica.
# owner: @api-team; trigger: horizontal scaling; review: 2026-12-02
```

Include:

- **What was simplified**, in one sentence.
- **Why it is safe for now**, including the condition that makes it safe.
- **The trigger to revisit**, such as a scale, a client version, a migration or a release.
- **The owner**, when the work outlives the session.
- **The date or revision** when the decision was made.

Use one marker per shortcut. Do not hide several decisions in one comment, and do not use `shortcut:` for a bug, an unknown or an ordinary TODO. A TODO is an unowned wish; a shortcut is a deliberate choice with a revisit condition.

### Record it in the ledger

Keep one deferral ledger with the current change record: the ECR's decisions and open items, or the issue when no ECR exists. A compact table is enough.

| Shortcut | Where | Why now | Risk if it persists | Trigger and owner | Status |
| --- | --- | --- | --- | --- | --- |
| Process-local permission cache | `src/auth/cache.py` | One replica in the accepted deployment | Stale permissions after a revoke on another replica | Horizontal scaling; @api-team | Open |

- Link the marker location, not a paraphrase.
- State the risk, not only the benefit. "Faster now" is not a risk statement.
- Give every open row a trigger and an owner. A shortcut with no owner is a finding, not a deferral.
- Keep closed rows until the change record closes. Remove a row only with the change that resolves it, and link the verification.
- If the shortcut lives in an acquired or generated file, do not edit that file. Record the deferral in the ECR or the owning authored companion, and note where the shortcut is encountered.

### Review and close

At review, check each `shortcut:` marker and ledger row:

- Is the simplification real and bounded, rather than missing requirements, safety or evidence?
- Is the stated trigger observable, and does someone own it?
- Does the risk description match what happens if the trigger arrives?
- Is the shortcut inside the accepted scope, or does it quietly change the design?

An unexplained shortcut, or one whose trigger has already arrived, is a review finding. Say what happens if it ships unchanged.

Before a release or readiness decision, scan the work products for open markers:

```bash
rg -n "shortcut:" .
```

Reconcile the result with the ledger. Closing a shortcut means making the intended change, running its evidence, removing the marker and ledger row in the same change, and linking the verification. If the team decides the shortcut is permanent, record that as an accepted limitation with its rationale and review date; do not silently delete the marker.

Do not use the ledger to defer trust-boundary validation, data-loss handling, security, accessibility or the evidence needed to support a claim. Those are part of the [smallest correct change](#add-the-least-solution). A shortcut that removes them is a defect with a note attached.

## Sources

The minimal-change ladder and the `shortcut:` marker convention are adapted from Ponytail ([repository](https://github.com/dietrichgebert/ponytail), commit [`ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`](https://github.com/dietrichgebert/ponytail/commit/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10)).
