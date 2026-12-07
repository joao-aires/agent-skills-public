# Work product: code, tests, migrations and configuration

A **work product** is the implementation artifact that realizes an accepted change: source code, tests, migrations, configuration or a generated contract. It is the implementation, and it is also verification and delivery evidence. It is not a second ECR; the [ECR](ecr.md) records the change, and the work product realizes it.

This reference owns the work product's identity, authority, home, relations and evidence. Language, framework, database, test and platform expertise owns its substance and quality. This reference does not prescribe code style.

| Field | Value |
| --- | --- |
| Set | Implementation |
| Standard | None; the project's language, framework and test conventions govern the content |
| Answers | Which code, tests and configuration realize this change, at which revision, and what evidence shows they work? |
| Absorbs | Source changes, tests, migrations, configuration, infrastructure definitions and generated schemas or API definitions |
| Default home | The application repository; a package path in a monorepo, or a package repository for a shared library |
| Status | `proposed`, `implemented`, `verified`, `released` or `superseded`, stated per claim |
| Written by | `implement` and `fix` |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A reader who was not in the conversation must be able to answer:

1. What behavior or contract does this work product implement?
2. Where does it live, and what is the authoritative revision?
3. Which change, requirement or decision does it realize?
4. What evidence shows it works, and what remains unverified?
5. What compatibility, migration or operating effect does it have?
6. Who owns it, and what must change when its boundary changes?

## Contract

| Field | Required |
| --- | --- |
| Identity | Repository-relative paths, package/module names and the current revision |
| Authority | Whether this is the canonical implementation or a generated/projected artifact |
| Home | Application repository, package repository or monorepo path |
| Relations | The ECR, issue, requirement, ADR or interface it implements or verifies |
| Maturity | Proposed, implemented, verified, released or superseded, per claim |
| Evidence | Commands, tests, CI run or runtime observation at the checked revision |
| Compatibility | Consumer contracts, migrations, configuration and rollout effects |
| Freshness | What triggers an update: behavior, contract, dependency, security or platform change |
| Owner | Team or role responsible for the work product |

### Relations

A work product usually has several relations:

- `implements` an ECR increment, accepted requirement or issue.
- `verifies` an acceptance case when it is a test.
- `documents` a contract when it is a generated schema or API definition.
- `decides` nothing by itself; a consequential choice belongs in an [ADR](adr.md).
- `releases` through a delivery record; the work product itself does not establish deployment.

Link the change record and the evidence, not every file in the repository.

### Evidence

Do not claim a work product is verified because it compiles, because a test exists or because CI is configured. Link the observed check and the revision. A merged work product is not released until a delivery record says so.

## Write it well

Preserve the established layout and build tooling. Keep generated artifacts linked to their source instead of maintaining competing copies.

Update the work product and its affected documentation in the same change when behavior, contracts, persistence, configuration or dependencies change. Reconcile the [software design description](sdd.md), ADRs, [runbooks](runbook.md) and API reference when their boundaries change. The [PR](pr.md) presents the work product for review, and the [release note](release-note.md) reports it once delivered.

Common failures:

- "verified" claimed from compilation, an existing test or configured CI;
- evidence from an older head rather than the checked revision;
- tests that do not observe the promised result, or omit denial and failure paths;
- contract, migration or configuration changes left unlinked;
- a consequential design choice made in code with no ADR;
- standing documents left stale after a boundary change.

## Readiness checks

Use the project's language, framework and test expertise for code quality, and the [quality bar](../quality-bar.md) for the handoff:

- Can a reviewer identify the intended behavior and the exact checked revision?
- Do the tests observe the promised result, including denial and failure paths where relevant?
- Are the affected contracts, migrations and configuration changes linked?
- Is the evidence at the current revision, not an older head?
- Are generated artifacts linked to their source rather than maintained as competing copies?
- Are the standing documents whose boundaries changed updated in the same change?

## Handoff

The verifier and release consumer need the identity, authority, relations, evidence and limits of the actual change. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

```markdown
Work product for ECR-57 (cursor pagination), revision a1b2c3d

- Identity: src/orders/list.ts, src/orders/cursor.ts, migrations/0042_orders_created_idx.sql, tests/orders/list.test.ts
- Authority: canonical; openapi/orders.yaml is generated from src/orders/schema.ts
- Relations: implements ECR-57 increment 2; verifies acceptance cases AC-3 and AC-4
- Evidence: `pnpm test orders` passed at a1b2c3d (CI run 9912); migration applied to staging copy, 41s
- Maturity: implemented and verified locally; not released
- Compatibility: breaking for `offset` callers; release note required
- Owner: orders team
```
