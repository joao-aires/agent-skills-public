# Idea to ECR: read-only sharing for saved searches

> Illustrative example, not a recorded model transcript. The repository, people and output are composites.

## Request

```text
Run intake on this request, then analyze it: should saved-search sharing ship in this release?
Read the product brief and the saved-search code. Return a scope decision and
the requirements that should go into the ECR. Do not implement.
```

## What the agent established

The repository already stores saved searches per user and resolves each result set through the same query service. There is no share table, no recipient model and no public URL. The product brief names three possible audiences: teammates in the same organization, external clients and anonymous visitors.

Intake classified the request as a feature in change mode: the accepted PRD already covers saved searches, so the request needs no `define` or `plan`. Analysis separated those audiences before choosing a scope. Two questions changed the result:

- **Who may open a shared link?** The accepted answer was authenticated members of the same organization. Anonymous access would add a public discovery and abuse surface that the release does not support.
- **What may a recipient do?** Read the result set and its filters. Editing, copying into their own account and commenting are out of scope.

A reversible assumption covered the rest: links expire after 30 days and the owner can revoke them. The agent stated it rather than asking a question that would not change the design.

## Decision

Proceed with a narrow release slice: owner-created, read-only links for authenticated organization members. Defer external recipients, anonymous access and collaborative editing. The decision is a scope decision, not an accepted design; the data model and endpoint still need design.

## ECR excerpt

```markdown
# Saved-search sharing

## Overview

Status: requirements accepted; design pending. Owner: Search team.

## Problem and scope

Members repeat the same searches and cannot hand a useful result set to a
teammate. This change adds a read-only link for an existing saved search.
It does not add collaborative editing, anonymous access or public discovery.

## Change and acceptance

| ID | Requirement | Acceptance |
| --- | --- | --- |
| R1 | An owner can create a link for a saved search | The link appears in the owner's share list and resolves to the current saved search |
| R2 | A recipient in the same organization can open the link | The recipient sees the saved filters and results, without edit controls |
| R3 | A recipient outside the organization cannot open the link | The request is denied after authentication, with no result data in the response |
| R4 | The owner can revoke a link | A revoked link is denied on the next request; existing browser tabs do not keep access |
| R5 | Links expire after 30 days by default | An expired link is denied and the owner sees the expiry in the share list |
| R6 | Existing saved searches and private defaults are unchanged | A search without a link behaves as before; no search becomes discoverable |

## Verification

Not performed. Design, implementation and checks are pending this record's
next phase.

## Decisions and open items

- Accepted: authenticated organization members only; anonymous access is out of scope.
- Accepted: links are read-only; recipients cannot edit or copy the search.
- Assumption: 30-day expiry and owner revocation are sufficient for the first slice.
- Open: whether link creation needs an audit event for the organization's retention policy. Owner: Security review.
```

## Evidence and gaps

- The product brief and the current saved-search code were read before scope was set.
- Acceptance rows name observable behavior, not implementation steps.
- The record does not claim design acceptance or verification.
- Not checked: usability of the share flow, notification to recipients, retention and audit requirements, and behavior for very large result sets.

The next activity is `design`, not implementation. The open audit question may change the design, so it stays visible rather than becoming an implicit assumption.

## Owning guidance

- [intake](../plugins/sdlc/skills/intake/SKILL.md) for the work type and route.
- [analyze](../plugins/sdlc/skills/analyze/SKILL.md) for requirements and acceptance.
- [ECR guide](../plugins/sdlc/skills/artifacts/references/types/ecr.md) and the [ECR contract](../plugins/sdlc/skills/artifacts/references/types/ecr.md) for the record.
