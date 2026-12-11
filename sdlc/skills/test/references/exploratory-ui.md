# Exploratory UI verification

Use this reference when a change affects what a user sees or does and the running application can be opened. Automated journey tests protect against regression; exploration finds what they did not anticipate: a layout that hides the button, a console error, a request that fails silently, a state nobody scripted.

## Open the running application

Start the application with the project's documented commands, as described in [writing and running tests](writing-tests.md#run-the-application-for-tests-that-need-it). Then operate it with the browser or computer-use tools the agent actually has: a browser automation tool, a browser extension, an in-app browser or desktop control. Use what is available; do not install a new tool or connect an external service to do this.

When no such tool is available, say so. Record exploration as not run with the reason, and do not describe the journey as verified from reading the code or the test output.

## Walk the journey against acceptance

1. Take the acceptance cases for the change and the journey they belong to.
2. Navigate as the intended user would, starting from the real entry point rather than a deep link, and complete each case.
3. Compare what you see with the expected result: content, state, feedback and what happens after reload.
4. Try the denial and failure paths: the wrong role, invalid input, an empty list, a slow or failing request where you can provoke one.
5. Look around the change for regressions in neighboring screens and states.

Use test identities and test data only. Do not submit real payments, send real messages or change shared data while exploring.

## Capture evidence

For each case, keep what a reader needs to trust the observation without repeating it:

- a screenshot of the resulting state, or a short recording where the tool supports one;
- console errors and warnings raised during the journey;
- failed or unexpected network requests, with status and endpoint;
- the URL, viewport, browser and revision.

Store evidence where the project keeps test artifacts, or link it from the change record; do not commit large binaries to the repository unless the project does so.

## Turn observations into results

A mismatch with an acceptance case is a [test finding](test-findings.md). A problem outside the acceptance cases (a console error, an inaccessible control, a broken neighbor) is also a finding; state which requirement or standard it affects, or that it affects none and is reported for information. A finding worth keeping becomes an automated test at the narrowest level that captures its cause.

Exploration is evidence about the build, browser and data you used. Record those limits; it does not establish behavior on other browsers, devices or roles you did not try.
