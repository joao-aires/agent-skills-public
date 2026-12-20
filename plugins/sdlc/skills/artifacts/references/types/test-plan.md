# Test plan: how the product is shown to work

The test plan states what is tested, at which levels, against which requirements, in which environments and with which gates. Its exit criteria are the milestone exit gates the project plan uses. It is not a list of test cases, which live in code, and it is not the per-change verification in an ECR, which cites the plan's levels and gates for one change. Like the ECR's planned verification, it is written with the requirements, before the implementation it covers: a change that adds a level, journey suite, environment or gate updates the plan first.

| Field | Value |
| --- | --- |
| Set | Standing document |
| Standard | ISO/IEC/IEEE 29119-3 (test documentation) |
| Answers | How do we know it works, at which levels and gates? |
| Absorbs | Test strategy, test levels, requirement coverage, evaluation sets and metrics for AI and data components, test environments and data, CI gates, milestone entry and exit criteria, test risks |
| Default home | Application repository `docs/testing/test-plan.md` |
| Status | `proposed`, then `accepted` |
| Written by | `test`; `plan` uses its gates as milestone exit criteria; a change that adds a level, environment or gate updates it |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A developer, reviewer or planner who was not in the conversation must be able to answer:

1. What is in scope for testing, and what is deliberately not tested?
2. Which levels exist (unit, integration, contract, end-to-end, non-functional), and what does each prove?
3. Which tests cover each SRS requirement, and which requirements have no coverage yet?
4. For AI or data components, which evaluation sets and metrics decide quality, with which thresholds?
5. Which environments and test data are used, and how is sensitive data handled?
6. Which checks run in CI, and which ones block a merge or release?
7. What must be true to start and to finish each milestone?
8. What are the testing risks, and who owns each part of the plan?

## Contract

```markdown
# <Product> test plan

- **Status:** proposed | accepted
- **Owner:**

## Scope and test items
Components, interfaces and quality attributes under test; exclusions with reasons.

## Test levels
For each level: what it proves, tools, where the tests live, and who maintains them.

## Requirement coverage
SRS ID to test level and test location; uncovered requirements marked with a reason.

## Evaluation sets and metrics
For AI and data components: datasets, how they were built and versioned, metrics, thresholds and when they are rerun.

## Environments and test data
Environments, how each is provisioned, test data sources, and handling of personal or production data.

## CI gates
Each automated check, when it runs, and whether it blocks merge or release.

## Milestone entry and exit criteria
Per milestone: what must hold to start testing and which results must pass to exit.

## Risks
Testing risks and gaps, such as flaky suites, missing environments or unmeasured attributes, with owners.

## Responsibilities
Who writes, runs and maintains each level and gate, and who decides a waiver.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Exit criteria name evidence, such as a passing CI job, a report or an evaluation run at a stated revision. A waived gate records who waived it, why and until when.

## Write it well

- **Levels by what they prove.** Describe each level by the risk it addresses: unit tests for logic, integration for boundaries with stores and services, contract tests for the [API specification](api-spec.md), end-to-end for critical journeys, non-functional for the SRS quality targets.
- **Trace to requirements.** Coverage is stated against [SRS](srs.md) IDs, not against files. A requirement with no test is visible as a gap rather than hidden.
- **Non-functional targets.** Each NFR with a target needs a test or monitor that can measure it under the stated conditions. If none exists yet, say so and name the owner.
- **Evaluation for AI and data.** A model, prompt or data pipeline is tested with a versioned evaluation set and metrics with thresholds. State how the set was built, how it avoids leakage from training or prompt examples, and when it is rerun.
- **Gates are decisions.** For each CI check say whether it blocks merge, blocks release or only reports. A check that never blocks is information, not a gate.
- **Milestone criteria.** Write entry and exit criteria per milestone so that `plan` can copy them into the [project plan](project-plan.md). Exit criteria are results, not activities ("contract suite passes on the release candidate", not "run contract tests").
- **Proportion.** A small service may need a page: levels, coverage of the critical requirements and the CI gates. Add sections as the product grows.
- **Security tests.** Include tests for the requirements the [security and privacy design](security-and-privacy.md) produced, with the same coverage rule.

Common failures:

- A plan that lists tools but not what each level proves.
- Coverage reported as a percentage of lines with no mapping to requirements.
- Quality targets in the SRS that no test measures.
- AI behavior judged by a few manual prompts with no set, metric or threshold.
- Exit criteria that describe effort instead of results.
- Gates that are skipped without a recorded waiver.

## Readiness checks

- Is the scope stated, with exclusions and reasons?
- Does each test level say what it proves and where its tests live?
- Is every accepted SRS requirement mapped to a level, or marked as an uncovered gap with an owner?
- Does every quality target have a test or monitor that can measure it?
- For each AI or data component, are the evaluation set, metrics and thresholds named?
- Are environments and test data described, including handling of personal data?
- Does each CI check say whether it blocks merge, blocks release or only reports?
- Does each milestone have entry and exit criteria stated as verifiable results?
- Are testing risks and responsibilities assigned?

## Handoff

`plan` uses the milestone exit criteria as gates in the project plan. `implement` and `fix` place new tests at the stated levels. An [ECR](ecr.md) cites the levels and gates its verification uses. `release` checks the release gates before shipping. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

> **Requirement coverage (excerpt)**
>
> | SRS ID | Level | Location | Status |
> | --- | --- | --- | --- |
> | FR-booking-001 | Integration, end-to-end | `tests/integration/booking_conflict_test.py`, `e2e/booking.spec.ts` | Covered |
> | NFR-perf-001 | Non-functional | `perf/booking.js` (k6, staging) | Gap: staging load profile not ready, owner: platform, by M2 |
>
> **Milestone M1 exit criteria**
>
> - Unit, integration and contract suites pass in CI on the release candidate commit.
> - End-to-end booking journey passes in staging.
> - AC-012 (concurrent booking) passes in staging, evidence linked.
> - No open defect of severity high or above against M1 requirements.
