# Verify before asking

Use this reference when an increment is built and the change needs to be run, tested and reviewed before the user sees it. Implementation, testing and review form one unit: it runs without stopping between steps and asks the user once, when the change is verified.

## Run the change locally

Find how the project starts: the README, AGENTS.md, the task runner, the package scripts or the commands recorded during setup. Start the dependencies the slice needs and then the application, with local or test configuration, on a local port. Wait for real readiness (a health endpoint, a log line, a page that loads) before testing; a started process is not a ready application.

| In scope without asking | Needs separate authority |
| --- | --- |
| Starting the application and its local dependencies | Deploying to any shared environment |
| Local databases, seed data and test identities | Writes to shared, external or production systems |
| Local browsers, drivers and computer-use tools the agent has | Sending email, messages or notifications to real recipients |
| Running the project's test, lint, type and build commands | Paid services, live payment providers or production credentials |

When the documented commands are missing, try the evident ones the project's manifests imply and record what worked; propose documenting them. When the application cannot start, treat it as the first finding: record the command, the error and the failing step, diagnose and repair it within scope. When a start needs something the work cannot provide (a secret, a licence, a hosted service), report that as a blocker with the exact missing piece instead of skipping the run silently.

Stop what you started when testing is done, and leave the environment as you found it.

## Loop through testing

Hand testing the revision, the accepted requirement IDs, the design, the planned verification and how the application was started. Testing runs the planned checks and the journey, and returns either a verification result with no open findings or [test findings](../../test/references/test-findings.md) in the four-part shape of [review findings](../../system/references/review-findings.md).

For each finding, decide whether it is valid. Repair a valid finding in the code, add or adjust a test where the finding exposed a gap, and hand the new revision back. Reply to an invalid finding with the evidence; do not change the code to satisfy it. Testing verifies the changed surface again and re-runs the affected regression.

Bound the loop:

- After two repair rounds on the same acceptance case without new evidence about the cause, stop and diagnose rather than trying a third variation.
- When passing would need a change to an accepted requirement, design or acceptance case, or access and authority the work lacks, stop that thread with a [decision request](../../system/references/ports/README.md#decision-request). Independent work can continue.
- Never weaken an assertion, skip a check or change the expected result to end the loop.

When testing runs in this context rather than a separate one, keep the roles apart in the record: the repair is implementation, the re-run is verification, and the record says the pass shared context.

## Review the verified change

When acceptance holds, run [review](../../review/SKILL.md) on the verified diff, from a context that did not write it when the host allows. Hand it the verification result as well as the diff. A fix made for a review finding goes back through testing for the changed surface before the unit is done.

## Ask once

When testing and review have settled, present:

- **What changed.** The behavior now true, the files or components touched and any deviation from the plan.
- **How it was tested.** Each command, journey and exploratory pass with its result, the revision and environment, the repair rounds and the evidence links.
- **What was not checked.** Surfaces, browsers, roles or environments outside the evidence, and why.
- **Open items.** Review findings not fixed, with their disposition, and any decision request.

Then ask one question: open the pull request or continue, or change something. Do not ask between implementation, testing and review, or offer to run the tests: running them is part of the unit. Ask earlier only when a decision only the user can make blocks the work.

When the request or work order already grants push and pull-request authority, that grant is the answer: give the same summary and continue to push, watch the pipeline and settle the comments.
