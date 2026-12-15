# Run review: learn from a flawed or blocked agent run

Read this when an agent run went wrong or stopped where it should not have, and when you manage agents and need to decide what to watch. A run review turns one bad run into one change that makes the next run better: a context fix, a skill change or an eval case.

## When to review a run

- The result left the work order's scope or write paths.
- The run claimed a result its evidence does not support, or certified its own work.
- It returned `blocked` on something the work order or the project documents should have answered.
- It looped, repeated a failed fix, or cost far more than similar work.
- It acted on text from a ticket, comment or retrieved page as if it were an instruction.
- Reviewers keep finding the same kind of defect across runs.

A single failed check that the run repaired inside its own loop is not a run review. That is the phase working.

## Review the run

Start from the records, not from memory: the [work order](ports/README.md#work-order), the [return record](ports/README.md#return-record), its evidence, the diff, the review findings and the host's log for the run.

1. **State the gap.** What the work order asked for, and what the run returned. Use the work order's objective, acceptance and stopping point as the reference.
2. **Find the first divergence.** Read the log for the first step where the run went wrong: a missed input, a wrong assumption, an ignored instruction, a missing permission. Later problems often follow from it.
3. **Name the cause** with the table below. Pick one primary cause. Note others only when they would need their own change.
4. **Make the smallest change** that would have prevented the divergence.
5. **Check the change.** Re-run the same work order, or add an eval case that reproduces the failure and passes after the change. A change that was not re-run is a hypothesis, and the record says so.

| Cause | Signal | Change |
| --- | --- | --- |
| Missing or wrong context | The work order lacked an input, named a stale revision or had vague acceptance; a project document was missing or contradictory | Context fix: correct the work order or its template, the standing document, the project's documentation or the artifact home map |
| Wrong or missing guidance | The skill said the wrong thing, said nothing about the situation, or two skills disagreed | Skill change in the owning skill, with the reasoning, through the collection's contribution process |
| Guidance ignored | The skill covered the case and the run did not follow it | Eval case first: reproduce it and measure how often it happens before rewording the skill |
| Missing host control | The run could do something its grant did not allow, or two runs wrote the same files | Host fix: lease, credentials, workspace isolation or review gate |
| Work too large or unclear | The run ran out of attempts or context, or the task needed decisions it could not make | Split the work order, tighten the stopping point, or send it back through intake |
| Ticket was wrong | The requested change was not what the requester needed | Reopen intake or requirements; this is not an agent failure |

Record the review where the team keeps its retrospectives, or in the change record of the work: run, expected, actual, first divergence, cause, change and how it was checked. When the same cause appears across several runs, take it to a [retro](../../retro/SKILL.md) rather than patching each run.

## Managing agents

People who manage agents own the parts that cannot be delegated: what is accepted, what is approved and what ships.

- **Sample the output.** Read a sample of return records, diffs and evidence blocks, not the summaries. Sample more when a skill, model, host or project changes, and for tiers that merge without a person's approval. Check the evidence against the CI run and the diff yourself.
- **Limit work in progress.** Do not dispatch more work orders than reviewers can review and approve in the same period. When the review queue grows, stop dispatching rather than lowering the review bar. Keep one writer per file set.
- **Own the gates.** Accepting a risk tier above the default, approving a commit, merging and releasing stay with named people. Check that the host enforces them, and that no agent approves its own work.
- **Watch the signals.** Blocked rate, rework (findings per change), runs with self-assessed evidence only, cost per stage, and decision requests that keep returning on the same topic. A recurring decision request usually means a missing product or design decision, not an agent problem.
