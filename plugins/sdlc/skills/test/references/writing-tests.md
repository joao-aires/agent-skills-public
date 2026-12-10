# Writing and running tests

Use this reference when you write integration, contract or automated UI tests, or run a suite against the running application. It covers the mechanisms that make those tests trustworthy. Choosing what to test is in [test design](test-design.md); operating the application by hand is in [exploratory UI verification](exploratory-ui.md).

## Start from the project's own tools

Read the existing tests, fixtures, helpers and commands before adding anything. Extend the suite the project already has, in its language, runner and folder layout. Add a new tool only when no existing one can observe the claim, and record the choice where the project keeps its conventions. For a stack's idioms and drivers, use the stack or testing expertise the agent can actually see; without it, use the tool's primary documentation.

## Integration tests

An integration test earns its cost by crossing a real boundary.

- **Use the real dependency where the risk is.** Run against the actual database engine, migrations applied, rather than an in-memory substitute with different semantics. Keep external providers behind controlled fakes in routine runs and name that boundary in the result.
- **Isolate data per test or run.** Create what the test needs, use unique identifiers, and clean up or roll back. A test that passes only after another test ran is broken.
- **Assert effects, not only responses.** After a write, read the stored state through a separate path. After a denied request, check that nothing changed.
- **Cover the failure path.** Make the dependency fail, time out or reject, and check the handling the requirement promises.

## Contract tests

When a change alters an interface another component or team consumes, check the agreement itself: request and response shapes, error forms, status codes and versioning. Test against the published specification or the consumer's recorded expectations, whichever the project uses. A provider that passes its own unit tests can still break its consumers.

## Automated UI tests

Automate the critical journeys named in the test design, not every rule combination; keep those at lower levels.

- **Drive the UI as a user does.** Locate elements by role, label or visible text rather than by CSS structure. A test that breaks on a class rename is testing markup.
- **Wait for conditions, not time.** Use the driver's retrying assertions on visible state. A fixed sleep is either too short on a slow run or wasted on a fast one.
- **Make each test independent.** Start from a known state, sign in with a dedicated test identity per role, and do not depend on test order.
- **Check what the user sees and what was stored.** Pair a visible-state assertion with a check of the persisted effect where the journey changes data.
- **Collect diagnostics on failure.** Keep the trace, screenshot, console errors and failed network requests the driver can record, so a failure can be diagnosed without a rerun.
- **Cover the states.** Loading, empty, error and denied states are part of the journey; a test of the happy path alone leaves them unproven.

Browser automation tools (Playwright and similar) and their command-line helpers differ in setup; follow the project's configuration and the tool's documentation, and say when a browser or driver is not installed rather than substituting a narrower check silently.

## Run the application for tests that need it

Integration, end-to-end and exploratory checks often need the application running. Start it with the project's documented commands (README, AGENTS.md, task runner or the setup record), on a local port, with local or test configuration.

1. Start the dependencies the slice needs, then the application, in the background where the tool allows.
2. Wait for real readiness: a health endpoint, a log line or a page that loads. A started process is not a ready application.
3. Run the checks against it, then stop what you started and leave the environment as you found it.

Running locally is within implementation authority; [verify before asking](../../implement/references/verify-before-asking.md#run-the-change-locally) lists what needs separate authority. When the application cannot start, that is a finding: record the command, the error and the step that failed.

## Execute in a useful order

Run fast, narrow checks first and broaden as they pass: the changed unit tests, then the affected integration tests, then the journey suite and the full relevant regression. A failure early saves the cost of the broader run.

Keep local commands aligned with CI so a local pass predicts a CI pass. Record each command with its result, the revision and the environment. A skipped, unavailable or failed required check leaves its claim partial even when the rest pass.

Diagnose a flaky test before changing waits or retries: find the race, shared state or environmental dependency. Retry a known-flaky check once and record the retry; do not raise timeouts or add retries to make a failure disappear.
