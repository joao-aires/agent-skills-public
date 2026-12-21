# Contract probe: a runnable stand-in for an interface before it is built

A contract probe is the validation evidence for a backend component: a runnable stub or mock of the planned interface, served from its draft [API specification](api-spec.md), that consumers call before the real service exists. It shows whether the contract serves its consumers, including errors, denials and pagination. It is not the implementation, and it is not a contract test of implemented behavior; that belongs to `test`.

| Field | Value |
| --- | --- |
| Set | Validation evidence for a backend component |
| Standard | The machine-readable contract the API specification uses (OpenAPI, AsyncAPI, GraphQL SDL or an MCP schema), served by a mock or stub |
| Answers | Can the consumers do their job against this contract, including its failure paths, before the service is built? |
| Absorbs | The mock or stub, the consumer calls tried against it, their results and the contract changes they caused |
| Default home | `prototypes/<interface>-probe/` in the application repository, linked from the API specification |
| Status | draft, proposed, accepted, superseded |
| Written by | `design`, before `plan` calls the milestone ready |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A consumer owner, and later the implementer, must be able to answer:

1. Which contract revision does the probe serve, and how do I start it?
2. Which consumer tasks were tried against it, and by whom?
3. What do success, validation errors, denials, conflicts and pagination return?
4. What did the consumers find, and what changed in the contract?
5. Is this contract revision accepted?

## Contract

```markdown
# <Interface> contract probe

## Contract revision
The API specification and machine-readable contract revision the probe serves.

## How to run it
Command or URL, port, seed data and the credentials or roles it simulates.

## Consumer tasks tried
Each consumer and the task it completed against the probe, with the calls made.

## Failure paths
Validation errors, denials, not found, conflicts, idempotent retries and
pagination, each with the response the consumer received.

## Findings and contract changes
What did not serve the consumer, the contract change made, and the revision tried again.

## Limits
What the probe fakes: persistence, timing, authorization, scale.

## Sources
One row per section: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

## Write it well

**Serve the draft contract, not a guess.** Generate the stub from the machine-readable contract where the toolchain allows it, so the probe and the specification cannot drift.

**Try real consumer tasks.** A consumer is the frontend, another service, an AI tool caller or a partner. Each task goes from its first call to its result, including the call that fails.

**Failure paths are the point.** Most contract defects show up in errors, denials, retries and pagination, not in the success case.

**Keep it disposable.** The probe answers whether the contract works for its consumers. Implementation builds the real service against the accepted contract, and `test` checks the service against it.

**Common failures:**

- a probe that returns only success;
- a hand-written mock that drifts from the specification;
- no consumer actually tried it;
- a probe result reported as implemented behavior.

## Readiness checks

| Check | Question |
| --- | --- |
| Revision | Does the probe name the contract revision it serves? |
| Consumers | Did each named consumer complete its main task against it? |
| Failure paths | Were errors, denials, retries and pagination exercised? |
| Changes | Is every finding either a contract change or a recorded decision? |
| Acceptance | Did the contract owner and the user accept this revision? |

## Handoff

`plan` needs the accepted contract revision before calling the milestone ready. Implementation builds against it, and `test` checks the real service's responses against the same calls. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# Saved searches API contract probe

## Contract revision
docs/api/saved-searches.openapi.yaml@4f1c2e9 (draft v0.3).

## How to run it
`npx prism mock docs/api/saved-searches.openapi.yaml` on port 4010; roles: owner, viewer.

## Consumer tasks tried
Web app: save, list, delete. Notification worker: list by owner.

## Failure paths
Duplicate name → 409 with `existing_id`; viewer delete → 403; page 3 of 2 → empty page, `next: null`.

## Findings and contract changes
The worker needed `updated_since`; added in v0.3 and tried again.

## Limits
No persistence; every request succeeds within 5 ms.

## Sources
| Section | Source |
| --- | --- |
| Failure paths | RFC 9457 for problem details |
| Consumer tasks tried | Not applicable; the consumers ran the calls |
```
