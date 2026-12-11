# Test design

Use this reference when acceptance criteria are being written or accepted, before implementation starts, or when a change reaches testing without a plan for how its acceptance will be shown. It covers choosing the test level, deriving cases from acceptance criteria and recording the plan where implementation will find it.

## Design the tests with the requirements

The QA view belongs next to the requirement it checks. When the acceptance cases for a change are written, decide for each one which test will show it, at which level, through which journey, with which data and in which environment. Record that plan in the change record's acceptance section ([ECR](../../artifacts/references/types/ecr.md#3-requirements-and-acceptance)). For larger work that adds a level, a journey suite, an environment or a gate, update the [test plan](../../artifacts/references/types/test-plan.md) as well.

The plan is complete when an implementer can write the tests alongside the code without asking what "works" means. It is not a list of test functions. Implementation may move a check to a better seam; it records the move instead of dropping the check.

## Choose the level by what it can prove

Pick the narrowest level that observes the promised result faithfully, then add a broader level only where a substitute would hide the risk.

| Level | Proves | Cannot prove |
| --- | --- | --- |
| Unit | A rule, calculation or state transition behaves as specified at a public interface | That collaborators, stores or the UI use it correctly |
| Integration | The code works with its real store, queue, file system or framework, including transactions and denied access | That a separately deployed consumer or provider agrees |
| Contract | A provider and its consumers agree on requests, responses, errors and versions | That the whole journey completes for a user |
| End-to-end | A critical journey completes through the real entry point, services and persistence | Every rule combination; keep those at lower levels |
| Exploratory | Someone operating the running application finds what scripted checks did not anticipate | Repeatable regression protection on its own |

A test of a component with a fake service establishes how the component handles that service's answers. It does not establish that the real service stores the right result. When a change crosses a boundary (a store, an API, a rendered UI, a native shell), at least one check must cross it.

Non-functional claims (latency, load, resilience, accessibility, AI quality) need their own observation: a passing functional test does not establish them. Name the measurement and its conditions in the plan, or mark it a gap with an owner.

## Derive cases from acceptance criteria

Start from each acceptance case: the starting condition, the action and the observable result. Then add the cases that a plausible wrong implementation would pass:

- **Denial and failure.** The actor without permission, the invalid input, the unavailable dependency, the timeout. Check that nothing changed as well as what was shown.
- **Boundaries and partitions.** Empty, one, many, the limit and one past it; each class of input that the rule treats differently.
- **State.** The result after reload, retry, concurrent edit or a second run; whether the stored state matches what the user was told.
- **Roles and data ownership.** The same action by a different role or on another user's data.
- **Preserved behavior.** The neighboring behavior the change must not alter.

For a defect, the first case is the reproduction of the reported failure. When the promise is a rule over an input domain, use [property-based testing](property-based.md) alongside the named examples.

Keep each assertion independent of the implementation's own success message. Observe the effect through a separate read: the stored row, the reloaded page, the denied request's unchanged state.

## Plan data and environments

- **Data.** Name the fixtures or seed data each case needs, who owns them and how they are isolated per run. Do not use production personal data; state how sensitive data is avoided or masked.
- **Environments.** Name where each level runs: in process, against a local service started with the project's documented commands, in CI or in a shared environment. A check that needs an environment the project does not have yet is a gap, not a pass.
- **Providers.** Decide which external services are real and which are controlled fakes, and say what each choice leaves unproven.

## Record it

In a compact record, one line per acceptance case is enough:

```markdown
Acceptance: R1 unit + integration (store), seed `two-users`, local → <result when run>;
R2 denial, integration, local → <result>; R3 journey, browser, local app → <result>.
```

In a full record, add the planned level, journey, data and environment to each acceptance row, and leave the result `Pending` until the check has run. The verification section later records what actually ran. A planned check is not evidence.
