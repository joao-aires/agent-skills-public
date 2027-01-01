# Backend

## What this is

Software that serves other software: APIs, services, workers, cron jobs, queue consumers and event handlers. It has no graphical user interface of its own; its behavior is judged through contracts, stored effects and failure handling.

## Design record must show

- the operations or jobs the service supports and their callers;
- the contract: request/response, events or commands, errors and versioning;
- which component owns the durable record and which checks permit the action;
- what must succeed together and what may complete later;
- concurrency, retry, idempotency and duplicate suppression;
- failure, timeout, cancellation and recovery behavior;
- data ownership, migration and compatibility;
- a sequence or contract artifact that lets a reviewer judge the direction.

## Typical artifacts

The validation evidence for a milestone is a [contract probe](../types/contract-probe.md), which consumers call before the component is built. `design` produces it and `plan` checks it is accepted; see [validation evidence](../software-types.md#validation-evidence).

Use the guide for the view that answers the question:

- [C4 view](../types/c4-view.md) for boundaries and responsibilities;
- [sequence view](../types/sequence-view.md) for ordering, retry and failure;
- [state machine](../types/state-machine.md) for long-running or multi-step work;
- [compatibility matrix](../types/compatibility-matrix.md) for consumers, versions and platforms.

Typical artifacts also include an API or event contract sketch, OpenAPI/protobuf/schema, data ownership or entity relationship view, and deployment or topology view. Use the [data-model contract](../types/data-model.md) for a durable data model and the [software design description contract](../types/sdd.md) for durable proposed or current C4/sequence views.

## Seam decisions

When the backend serves a frontend, AI component or external consumer, decide once:

- error and denial semantics the consumer maps to behavior;
- empty, not-found, conflict and validation distinctions;
- pagination, ordering and freshness;
- authentication, authorization and tenant boundaries;
- idempotency, retry and duplicate-submit behavior;
- versioning and compatibility guarantees.

## Variants and constraints

| Variant | Expertise to look for |
| --- | --- |
| REST API | API design: resources, contract, versioning |
| GraphQL, gRPC or event-driven service | Service design plus the accepted protocol guidance |
| Worker, cron or queue consumer | Service design: durable work, retries, completion |
| SaaS backend | SaaS and service design: tenancy, entitlements, billing |
| Python/FastAPI service | Python backend: conventions and persistence |
| PostgreSQL schema | PostgreSQL: schema, transactions, performance |
| JVM/Kubernetes/AKS runtime | Operations platform: resources, tuning, cost |

These are constraints, not separate software types.

## Verification that counts

- contract or integration test against the real consumer shape;
- concurrency and retry behavior exercised;
- duplicate suppression or idempotency observed;
- migration and rollback checked on populated data;
- failure and recovery behavior observed, not inferred;
- the deployed or intended target distinguished from a local run.

## Optional specialists

Service-contract design, the backend language, database and operations platform expertise in use, [software security](../../../software-security/SKILL.md), the [observability](../../../software-architecture/references/observability-and-monitoring.md) and [recovery](../../../software-architecture/references/reliability-disaster-recovery.md) design references and the [runbook reference](../types/runbook.md), as applicable. If absent, retain the contract, ownership, failure and evidence reasoning. Find them for each section with the [expertise rule](../../../system/references/composition.md#search-expertise-per-section).

## Not required

Wireframes, visual direction, UI accessibility or a rendered interface slice.

## Example

A saved-searches API:

```markdown
- Affected type: backend
- Operations: create, list, delete
- Ownership: saved search belongs to the authenticated user
- Contract: request/response, errors, pagination
- Failure: duplicate create, retry safety, partial failure
- Artifact: sequence for create/retry plus contract sketch
- Frontend: not affected — no UI in this change
```
