# Test findings and the repair loop

Use this reference when a test, a run of the application or an exploratory pass shows that the change does not meet its acceptance, or when evidence for a claim is missing. Test findings go back to implementation in the same shape as review findings, and implementation repairs and re-tests until acceptance holds.

## Shape

A test finding follows the four parts in [review findings](../../system/references/review-findings.md): what happens now, the problem, the smallest fix and the consequence of skipping it. It uses the [finding](../../system/references/ports/README.md#finding) record with the axis `acceptance` for a failed or contradicted acceptance case and `evidence` for a missing or weak check. Testing adds what makes the observation reproducible:

| Part | For a test finding |
| --- | --- |
| **Location** | The acceptance ID or requirement it affects, and the file, screen or endpoint where it shows |
| **What** | The observed result, with the command or scenario, data, revision and environment that produced it |
| **Problem** | The expected result from the acceptance case, the difference, and whether it was observed or is suspected |
| **Fix** | The smallest change the evidence points to, or "diagnose" when the cause is not yet known |
| **If we skip it** | Which claim stays unproven or false, for whom, and who would have to accept that |

Attach the evidence: the failing assertion line, the screenshot, the console or network error. A long log is not evidence; the line that shows the failure is.

Separate the kinds of failure before reporting: a product defect, a test or fixture error, an environment or tooling problem, a stochastic result, or a missing capability. Only a product defect reopens the code. Fix a broken fixture or harness as diagnosis and say so; report a missing tool or environment as a limit.

## The loop

Implementation, testing and review form one unit that runs without asking the user between steps.

1. **Implement** finishes an increment, runs the application locally and hands the revision to testing.
2. **Test** runs the planned checks and exploration and returns findings, or a verification result with no open findings.
3. **Implement** decides whether each finding is valid, repairs the valid ones, adds a regression test where useful and hands the new revision back.
4. **Test** verifies the changed surface again and re-runs the affected regression.
5. When acceptance holds, **review** runs on the verified change.

Testing does not repair production code it is certifying. When testing runs in the same context as implementation, the repair is still implementation work: record it as a repair and verify it in a separate pass.

## Bounds and escalation

Stop the loop and escalate with a [decision request](../../system/references/ports/README.md#decision-request) when:

- the same acceptance case fails after two repair rounds without new evidence about the cause;
- passing would require changing an accepted requirement, design or acceptance case;
- the fix needs access, a service or authority the work does not have;
- the requirement is ambiguous and the evidence supports more than one reading.

The decision request states the finding, the options with their trade-offs and a recommendation. Do not weaken an assertion, skip a check or adjust the expected result to end the loop: a check that now asserts less is not a passing check.

## Close the loop

Record each round in the change record's verification section: the finding, the repair revision and the re-test result. When acceptance holds and review has run, the unit is ready to present: what changed, how it was tested, what was not checked, and the question of what comes next.
