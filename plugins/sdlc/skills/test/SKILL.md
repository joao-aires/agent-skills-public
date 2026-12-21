---
name: test
description: >-
  Connects an outcome to observable acceptance, runs the checks and stops at a verification
  result with gaps. Use when a change needs tests or evidence, or checks fail or flake.
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: testing
  scope: generic
  invocation: both
---

# Testing

Testing connects the requested outcome to observable acceptance and selects checks that can observe it. It reports what was actually established at the stated boundary, and owns acceptance evidence, suite health, the delivery consequences of the result, and the remaining gaps.

Read [system](../system/SKILL.md) for scope and stopping point. Use [Git contributions](../git-contributions/SKILL.md) for the objective worktree and contribution flow. **Search expertise before writing.** Run the [expertise search](../system/references/composition.md#search-expertise-per-section) as a step and show its result: the sections of the test plan or verification record you will write, the kinds of check in scope (journey, contract, performance, AI evaluation) and the stack's test tooling are the subjects; for each, list the skills this session offers or "none found", then load what applies.

## At a glance

- **First:** run the [expertise search](../system/references/composition.md#search-expertise-per-section) on the work record's `Profile:` line and this step's own checks: the kinds in scope, such as user journeys in a browser or app, contracts, performance or AI evaluation, the stack's test tooling and the test plan sections you will write. Show the list and load what applies before writing tests.
- **Produces:** tests for the new behavior, the verification result mapped to requirement IDs at the checked revision, and the test plan for larger work, each record ending with its `## Sources`, and this step's line under `## Expertise by step`.
- **Stops at:** the verification result and its gaps; findings go back to implementation, and certifying is not repairing.
- **Next:** Load the `review` skill on the verified change, without asking, inside the implement, test and review loop. It runs in full from its own **First** item, its own search included. Findings return to the `implement` or `fix` skill.

## Design the tests with the requirements

Test design starts when acceptance is written, not after the code. Read accepted decisions, instructions and affected contracts; preserve the existing architecture and UI direction unless changing them is the objective. A conversation can be sufficient scope.

Describe what will be different when the work succeeds: the starting condition, the action and the result a user or another consumer can observe. Include stored changes and denied actions where they matter, so a check can catch an implementation that looks successful while leaving the application in the wrong state. For a defect, reproduce the failure before repairing it; use [diagnosing-bugs](../diagnosing-bugs/SKILL.md) or [tdd](../tdd/SKILL.md) where their method fits.

Use the testing row of the [documents by phase and software type](../artifacts/references/catalog.md#documents-by-phase-and-software-type) table for what each component type adds, such as the evaluation sets of an AI component or the compatibility matrix of a library. For each acceptance case, decide which test shows it, at which level, through which journey, with which data and in which environment. Record that plan with the acceptance cases in the change record, and in the test plan for larger work. Read [test design](references/test-design.md) when choosing levels (unit, integration, contract, end-to-end, exploratory), deriving cases from acceptance criteria, or planning data and environments.

Keep material criteria stable: change them only when the requirement has changed for a reason, and investigate a mismatch before adjusting the expected result. Record consequential assumptions and unavailable capabilities, so a later report cannot turn an unexecuted check into a success claim.

Agree the test seam before implementation writes tests: prefer an existing seam, then the highest useful one. When the seam's shape is unsettled, use [codebase-design](../codebase-design/SKILL.md). When the promise is a property over an input domain, read [property-based testing](references/property-based.md) and keep example tests for the named outcomes.

## Match evidence to the claim

Inspect the existing tests and project commands before adding another layer. Prefer the narrowest check that exercises the behavior faithfully, and cross a real boundary when a substitute would hide the risk. Keep assertions independent enough to catch a plausible faulty implementation.

| Claim | Sufficient kind of evidence |
| --- | --- |
| Implemented | Relevant code/configuration exists; missing behavior is identified. |
| Behavior verified | Affected acceptance, failure and authority cases ran at the stated persistence/provider/platform boundary. |
| Ready for deployment | Required checks pass and applicable configuration, compatibility, migration and recovery consequences are resolved. |
| Verified after deployment | The intended revision is served and the affected journey works in the named target. |

For an improvement, the claim is the quality goal: measure the baseline before the change and again after it, with the same method, data and environment, and compare both with the target. A result that cannot be measured that way is reported as unmeasured, not as improved.

A build, screenshot, transport response or runner narrative establishes only its own boundary. Use independent observable outcomes for important effects, including persistence and denied access. Verify proposed corrections as well as the current defect, and distinguish a measured result from a hypothesis or an unexecuted check.

| Changed concern | Verification owner |
| --- | --- |
| Domain logic | Focused behavior/regression tests at useful public interfaces |
| API, stored state or authority | Real contract/persistence integration and allowed/denied outcomes |
| UI or user journey | Automated journey tests in the project's browser or platform driver, implemented component states, and [exploratory verification](references/exploratory-ui.md) of the running application |
| Dependencies/configuration/runtime | Relevant lint/type/schema/build and actual startup/configuration checks |
| Delivery or data migration | Delivery expertise, compatibility and recoverability |
| Latency/load or controlled failures | Implementation expertise matching the selected load-test tool or [testing-resilience](../testing-resilience/SKILL.md), selected by the claim |

## Check against the validation evidence

When the design produced [validation evidence](../artifacts/references/software-types.md#validation-evidence) for a component, the accepted evidence is part of acceptance. Check the implemented result against it:

| Type | Check |
| --- | --- |
| Frontend | The running screens and states against the accepted prototype, journey by journey |
| Backend | The real service's responses against the contract-probe calls, including the failure paths |
| AI | The evaluation set's scores against its thresholds, at the shipped model, prompt and context revision |
| Library/CLI | The usage examples run against the real interface, with the recorded output and exit codes |

A difference is a test finding, unless the evidence was wrong and the design is reopened to change it.

## Write and run the tests

Read [writing and running tests](references/writing-tests.md) before writing integration, contract or automated UI tests, or running checks against the running application. Read [exploratory UI verification](references/exploratory-ui.md) when a change affects what a user sees or does: open the running application with the browser or computer-use tools you actually have, walk the journey, compare it with acceptance and capture screenshots and console or network errors.

Tests are written with the behavior, not after it. New or changed behavior gets new or changed automated tests: each new or changed route, screen state, endpoint or rule gets a test that observes it at the narrowest faithful seam, such as a new page's empty, error and populated states, or a new endpoint's allowed and denied calls. Screenshots and a walk-through add evidence; they do not replace the test. When no automated test can observe a behavior, record why and the evidence that stands in. A change that adds behavior and leaves the suite as it was is not verified.

For each useful increment:

1. Run the affected fast checks and exercise the changed path, with the services it needs, against the application started from its documented commands.
2. Inspect outcomes, diagnostics and relevant state against the accepted criteria. A passing assertion can still exercise the wrong route, use a privileged identity or bypass persistence.
3. Diagnose each discrepancy before deciding whether the application, fixture or environment is wrong. Add coverage for an observed failure at the smallest boundary that captures its cause. Do not silently alter production behavior, weaken assertions or inflate retries to pass.

Use isolated test data and controlled providers. Mocks demonstrate application handling; live integrations and native clients need their own evidence. Keep expensive load, fault and live-model checks at risk-appropriate milestones. Before completion, run the required broader regression, exercise the affected entry points and production build or start path, and keep client, service and container configuration consistent. A failed required command or missing driver leaves its claim partial even when other tests pass.

## Return findings to implementation

When a check or exploration shows the change does not meet acceptance, return a test finding to implementation in the same four-part shape as a review finding. Implementation repairs, testing verifies the changed surface again, and the loop repeats until acceptance holds or a decision only a person can make is needed. Read [test findings and the repair loop](references/test-findings.md) for the finding shape, failure classification, repair bounds and escalation.

When implement hands a change to testing, continue without asking the user: the loop asks once, when the change is verified, as [how each step stops](../system/references/transitions.md#how-each-step-stops) describes. Repeated failure without new evidence calls for diagnosis, not retries. Human decisions resolve product and taste questions; agent self-rating cannot supply that acceptance.

## Start from artifacts, not from the implementer's context

When this activity runs as a delegated context, it is the testing delegate for one thread. Start from the accepted requirements, the design and the actual revision, and read the evidence yourself. If the change can only be verified by asking the implementer what it meant, the handoff is incomplete: name the missing artifact. The [delegation](../system/references/delegation.md) envelope is what should have carried it.

A verifier that repairs what it just certified removes the independence it was created for. Repair to diagnose (a fixture, a harness, a reproduction) and report the finding. A repair that changes production behavior goes back to implementation, and the changed surface is verified again in a fresh pass.

## Carry delivery consequences forward

Keep local and CI checks aligned, permissions and secrets protected and dependencies reproducible. Find delivery expertise for artifact and configuration compatibility, promotion and recovery with the expertise rule. For changed critical journeys, keep accepted outcome and latency definitions, observation boundaries and runbook links aligned.

- Distinguish admission, durable effects, acknowledgement and completion so retries preserve the business invariant.
- Use the [reliability](../software-architecture/references/reliability.md) and [observability](../software-architecture/references/observability-and-monitoring.md) references for operational targets; report unmeasured targets as such.
- Data-destructive migrations need compatibility and recovery evidence beyond application rollback.

## Maintain trustworthy coverage

Diagnose flaky checks before changing waits or retries. A necessary quarantine records owner, reason, replacement evidence and repair condition as an explicit coverage gap. Remove redundant tests only after equivalent coverage exists. Choose tests by behavior and risk rather than a coverage percentage. Keep affected knowledge current. For deprecation or removal, read [retiring behavior](references/retiring-behavior.md) before removing consumers, data or operating resources.

## Stopping point

Apply [artifact assurance](../artifacts/references/assurance.md) to compare checked behavior with accepted requirements, protected existing behavior and the proposed design. Missing or failed acceptance evidence remains explicit nonconvergence, not a green result.

Record observations at the checked revision and target: the tests added or changed for the new behavior, the command or scenario, environment, result, evidence path, failed, skipped and unavailable checks, findings with their repair rounds, coverage gaps and design differences. Write them to the change record when authorized, or return a structured record. A test plan or verification record ends with its [`## Sources`](../artifacts/references/quality-bar.md#7-sources), and the step fills its line under `## Expertise by step`; without them the result is not complete. Map each acceptance row to the requirement IDs it establishes; a requirement with no row is a coverage gap, not a pass. Distinguish planned, implemented, verified and deployed states, and the initial implementation, later repairs, independent review and the revision actually exercised. An interrupted run is not proof it would never have completed. Return results, artifacts, boundaries and the next action.

Apply [artifacts](../artifacts/SKILL.md) to the ECR sections this activity uses or produces, and [coordination storage](../artifacts/references/storage/coordination.md) to locate the authorized filesystem or provider. Read [project conventions](../project-conventions/SKILL.md) for the project's checks and run commands.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Discipline.** For user-journey testing, browser automation, performance and AI evaluation methods, use installed testing expertise when it is available.
- **Operations platform.** For the pipeline, artifact promotion and environment mechanics behind delivery checks, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
