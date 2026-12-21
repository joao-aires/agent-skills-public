# Accepted design to implementation evidence: read-only sharing

> Illustrative example, not a recorded model transcript. The repository, people, output and commit are composites.

## Request

```text
Use implement to build the accepted read-only sharing design in ECR.md.
Work in the objective's feature branch, keep the change inside the accepted
scope and stop at a pushed, green PR without merging.
```

## Accepted design excerpt

```markdown
## Solution design

Status: accepted. Decision owner: Search team. Revisit if external recipients
enter scope.

- A share row stores the saved-search id, creator, organization, creation time,
  expiry and a SHA-256 hash of a 128-bit random token. The token itself is
  returned once at creation and never stored in plaintext.
- The read endpoint resolves the token hash, checks expiry and revocation, then
  requires an authenticated session in the same organization as the saved
  search. It returns the saved filters and result page, with no mutation route.
- Revocation marks the row revoked and invalidates the cached share record.
- No public slug, no anonymous route, no recipient-side copy action.

Rejected alternative: a signed URL carrying the filters. It would expose filter
contents in logs and make revocation depend on key rotation.

## Implementation strategy

1. Share storage, token creation and revocation, with unit tests.
2. Read endpoint and organization check, with request tests.
3. Owner-facing list and revoke control, with the existing component patterns.
```

## What the implementation did

The agent read the accepted design, the existing authorization middleware and the saved-search query path. It then implemented three verified slices:

1. Added the share table migration, creation and revocation service, and tests for expiry, cross-organization denial and idempotent revoke.
2. Added the read endpoint. It reuses the existing query service and result serializer rather than introducing a second query path.
3. Added the owner list and revoke control with existing components. It did not add a new design-system primitive.

The change stayed inside the accepted scope. The agent did not add an anonymous route, a recipient copy action or an audit event that the open security question had not settled.

## Verification excerpt

```markdown
## 6. Verification and release

Implementation revision: 7c1e4ab. Target: pull request, not merged.

| Check | Command | Result |
| --- | --- | --- |
| Unit and request tests | `python -m unittest discover -s tests` | 42 passed, 0 failed, 0 skipped |
| Lint and type check | `ruff check .` / `mypy app` | clean |
| Migration up and down | `alembic upgrade head` / `alembic downgrade -1` | applied and reverted on the test database |
| Cross-organization denial | request test with a member of another organization | 403, no result data in the body |
| Expired and revoked links | request tests with frozen clock and revoke call | 410 for expired, 404 for revoked |
| Unchanged private search | existing saved-search suite | passed without fixture changes |

Release and deployment are not applicable to this pull request.

## 7. Decision history and references

- Accepted design: this record, solution-design section.
- Review finding F1: revoked share served from cache for up to five minutes.
  Fixed by invalidating the cache entry on revoke; regression test added.
- Not checked: load at production result sizes, notification to recipients,
  and external-recipient behavior, which is out of scope.
```

## Review finding, in the four-part shape

```markdown
### [must fix] Revoked share remains readable from the cache

- **What:** The read endpoint resolves a share through the five-minute result
  cache, but revoke only updates the share row.
- **Problem:** A holder of a revoked link can keep reading the saved results for
  up to five minutes, which contradicts R4's "denied on the next request".
- **Fix:** Invalidate the share cache entry in the revoke path and add a request
  test that revokes between two reads.
- **If we skip it:** Revocation is not effective for the cache window; the
  release would ship a weaker promise than the accepted requirement. Owner:
  Search team.

**Not checked:** Cache behavior under multi-replica invalidation. The accepted
deployment is single-writer for this release; horizontal scaling is a separate
decision.
```

## Stopping point and gaps

The branch was pushed with green checks and every review comment resolved or answered. The work stopped before merge, deployment and production verification. The ECR records the implemented and verified claims at the pushed revision; it does not claim release.

Not checked: client-side accessibility review of the new control in a real browser, production-size load, multi-replica cache behavior and external-recipient access.

## Owning guidance

- [implement](../plugins/sdlc/skills/implement/SKILL.md) for the increments, review and stopping point.
- [test](../plugins/sdlc/skills/test/SKILL.md) for the evidence.
- [minimal change](../plugins/sdlc/skills/system/references/proportion.md#add-the-least-solution) for reuse and the smallest correct addition.
- [git-contributions](../plugins/sdlc/skills/git-contributions/SKILL.md) for the worktree, commit and pull request.
- [ECR guide](../plugins/sdlc/skills/artifacts/references/types/ecr.md) for the verification record.
