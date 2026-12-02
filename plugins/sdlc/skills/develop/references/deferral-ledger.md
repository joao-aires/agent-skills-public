# Deferral ledger

Use this reference when work deliberately takes a shortcut that is safe now but should be revisited. The aim is to keep "later" from becoming "never" without turning every ordinary reversible choice into process.

The marker convention is adapted from Ponytail's `shortcut:` comments ([repository](https://github.com/dietrichgebert/ponytail), commit [`ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10`](https://github.com/dietrichgebert/ponytail/commit/ebd8654c2c627f721eb8f9c0d1bd4090a29f9e10)). Only the marker and ledger practice is adopted here; the persona, mode levels, commands and benchmark claims are not.

## Mark the shortcut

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

## Record it in the ledger

Keep one ledger with the current change record: the ECR's decisions and open items, or the issue when no ECR exists. A compact table is enough.

| Shortcut | Where | Why now | Risk if it persists | Trigger and owner | Status |
| --- | --- | --- | --- | --- | --- |
| Process-local permission cache | `src/auth/cache.py` | One replica in the accepted deployment | Stale permissions after a revoke on another replica | Horizontal scaling; @api-team | Open |

Rules for the ledger:

- Link the marker location, not a paraphrase.
- State the risk, not only the benefit. "Faster now" is not a risk statement.
- Give every open row a trigger and an owner. A shortcut with no owner is a finding, not a deferral.
- Keep closed rows until the change record closes. Remove a row only with the change that resolves it, and link the verification.
- If the shortcut lives in an acquired or generated file, do not edit that file. Record the deferral in the ECR or the owning authored companion, and note where the shortcut is encountered.

## Review and close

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

Do not use the ledger to defer trust-boundary validation, data-loss handling, security, accessibility or the evidence needed to support a claim. Those are part of the minimum correct change; see [minimal change](../../implement/references/minimal-change.md). A shortcut that removes them is a defect with a note attached.
