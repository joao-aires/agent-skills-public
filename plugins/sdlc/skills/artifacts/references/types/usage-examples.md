# Usage examples: runnable calls against a planned public interface

Usage examples are the validation evidence for a library or command-line tool: short, runnable programs or command sessions that do the main tasks against the planned public interface, written before the interface is built. They show whether the surface is pleasant and complete to use. They are not the reference documentation or the tests; the [API specification](api-spec.md) records the surface, and `test` checks the implementation.

| Field | Value |
| --- | --- |
| Set | Validation evidence for a library or CLI component |
| Standard | None formal; runnable examples in the consumer's language or shell, one per main task and one per main failure |
| Answers | Can a consumer do the main tasks with this interface, in code or commands that read well, before it is built? |
| Absorbs | Example programs or command sessions, the expected output, the failure examples and the interface changes they caused |
| Default home | `examples/` in the application repository, linked from the API specification's examples |
| Status | draft, proposed, accepted, superseded |
| Written by | `design`, before `plan` calls the milestone ready; implementation keeps them running |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

The user, and later the implementer, must be able to answer:

1. Which consumer tasks do the examples cover?
2. What does each example look like, and what output does it expect?
3. What does a consumer see when a call fails, and what exit code or error do they get?
4. How do the examples run against the planned interface before it exists?
5. What changed after review, and are the examples accepted?

## Contract

```markdown
# <Package or tool> usage examples

## Tasks covered
The main consumer tasks, and the tasks deliberately left out.

## Examples
One runnable example per task, with the expected output.

## Failure examples
The main failure per task: the error, message and exit code the consumer sees.

## How they run
The stub, signature file or skeleton the examples run against now, and the command.

## Review and revisions
What the reviewer found awkward or missing, what changed, and the revision.

## Limits
What the stub fakes, and the platforms or versions not tried.

## Sources
One row per section: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

## Write it well

**Write the caller's code first.** The examples are the interface seen from outside. If an example needs a comment to explain a call, the call needs a better name or shape.

**Make them run.** Compile or execute the examples against a stub, signature file or skeleton, so a typo in the planned surface shows up now. Unrun examples are prose.

**Show failure.** Every main task has a failure example with the exact error type, message and exit code. Consumers write against failures as much as against success.

**Keep them.** Implementation turns the examples into documentation and smoke tests that run in CI.

**Common failures:**

- examples that cannot run;
- only the success path;
- examples that use internals the public surface does not export;
- no example for installation or the first call.

## Readiness checks

| Check | Question |
| --- | --- |
| Coverage | Does each main task have an example? |
| Runs | Did every example run against the stub, with the output recorded? |
| Failure | Does each task show its main failure, with error and exit code? |
| Surface | Do the examples use only the planned public interface? |
| Acceptance | Did the user accept the examples and the surface they imply? |

## Handoff

`plan` needs the accepted examples before calling the milestone ready. Implementation makes them pass against the real interface, and `test` runs them as smoke tests. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# logship CLI usage examples

## Tasks covered
Install; tail a service's logs; ship a file. Out: plugins.

## Examples
$ logship tail api --since 10m
2026-12-15T10:02:11Z api INFO started

## Failure examples
$ logship tail unknown
error: service "unknown" not found (exit 3)

## How they run
Against cmd/logship stub commands that print the planned output; `make examples`.

## Review and revisions
Reviewer wanted `--since` to accept dates; added in revision 2.

## Limits
Windows not tried.

## Sources
| Section | Source |
| --- | --- |
| Failure examples | The CLI Guidelines (clig.dev) for exit codes |
| How they run | Not applicable; the project's existing Makefile |
```
