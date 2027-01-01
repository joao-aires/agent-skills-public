# Run records

A committed run record is the evidence a decision cites: which cases ran, at which revision, with which
model, with and without Conditor, and how each repeat ended. Records are kept only when a decision depends
on them. No record has been committed for the current harness yet; `legacy/` holds earlier, non-comparable
records (see [legacy/README.md](legacy/README.md)).

`process-outcomes.json` is not a harness record. It holds the counts from an ad hoc with-and-without trial, graded by [`process-outcomes.py`](../scripts/process-outcomes.py) and drawn in the README figure. [Process outcomes](../README.md#process-outcomes-with-and-without-sdlc) describes it.

## Location

```text
evals/records/<date>-<revision>[-<gate>]/
  record.json   machine-readable record (schema 4)
  summary.md    the same run as tables
```

`<date>` is the run's start date (UTC), `<revision>` the first 12 characters of the commit the run used and
`<gate>` the run mode (`pr`, `ci`, `nightly`, `full` or `case`). Traces, raw promptfoo output and
changed-file excerpts stay in the git-ignored `.runs/` directory; they contain workspace paths and
unreviewed agent output.

## Produce a record

A model run needs a client (OpenCode or Claude Code), a model and, for OpenCode, a seeded data home; see
[providers](../README.md#providers).

```sh
# Three repeats (the default) of the PR gate, with and without Conditor skills.
npm --prefix evals run eval:pr -- --variant both

# One case, five repeats, baseline only.
npm --prefix evals run eval:case -- compact-ecr-local-fix --repeats 5 --variant baseline

# Copy the run's record.json and summary.md here, then commit them.
npm --prefix evals run record:keep -- .runs/<run-dir>
```

Run from a clean checkout. `record:keep` warns when the run used uncommitted changes, because the revision
then does not reproduce it. Never edit a record by hand or write one without a run.

## Fields

`record.json` has seven parts.

| Part | Field | Meaning |
| --- | --- | --- |
| `run` | `id`, `timestamp` | Run directory name and start time |
| | `gate` | Run mode: `pr`, `ci`, `nightly`, `full` or `case` |
| | `revision`, `dirty` | Commit under test (`EVAL_BUILD` or `git rev-parse HEAD`) and whether the tree had uncommitted changes |
| | `variants`, `repeats` | Variants run and the number of repeats per case and variant |
| `subject` | `provider`, `provider_version` | Client harness (`opencode` or `claude-code`) and its reported version |
| | `model` | Model id passed to the client |
| | `build`, `data_home`, `config` | Build label, data-home mode and configuration isolation |
| `totals` | per variant | `runs`, `pass`, `fail`, `error`, `tokens`, `cost_usd`, `duration_ms` |
| `cases` | per case and variant | The same tallies across repeats |
| `stages` | per stage and variant | `turns`, `tokens`, `cost_usd`, `duration_ms`, summed from each run's turns; a turn takes its `expect.turns[].stage` label or the case stage |
| `models` | per variant and model | `input`, `output`, `cache_read`, `cache_write`, `cost_usd` summed over runs; subagents on another model get their own row |
| `runs` | one entry per case, variant and repeat | See below |

Each entry in `runs`:

| Field | Meaning |
| --- | --- |
| `case`, `gate`, `stage`, `kind` | Case id and its metadata |
| `variant` | `conditor` (the case's bundles installed) or `baseline` (no Conditor skills) |
| `repeat` | 1-based repeat index |
| `verdict` | `pass`, `fail` (a deterministic check failed) or `error` (the run did not complete) |
| `score`, `reason` | Contract score and the failing checks, or the error |
| `exit` | Client exit code |
| `tokens`, `cost_usd`, `duration_ms` | Usage reported by the client and wall time |
| `model`, `provider`, `provider_version` | As run |
| `usage_by_model` | Tokens and cost per model the run used, as the client reported them |
| `bundles` | The bundles installed; an install-size case runs once per entry |
| `skills` | Skill source directories configured for the session (empty for `baseline`) |
| `tools`, `changed_files` | Tools used and files changed in the workspace |
| `loaded_skills` | Skills the session loaded, read from skill-tool calls and `SKILL.md` reads in the trace |
| `turns` | One entry per turn (one for a single-prompt case): `turn`, `stage`, `exit`, `tokens`, `cost_usd`, `duration_ms`, `loaded_skills`, `changed_files`, `reply` (the simulated user's rule that started the turn), `status_changes` (document statuses the turn changed) and `usage_by_model` |
| `output` | First 3000 characters of the final text |
| `judge` | Advisory judge result when the case has a rubric and the judge ran |
| `workspace`, `trace` | Local paths at run time; they do not exist on another machine |

## Reading a record

The baseline variant answers "what does the same model do without Conditor?". It never gates: only
`conditor` runs set the exit code. Compare variants case by case and repeat by repeat; a pass rate over three
repeats is an observation, not a calibrated estimate. The baseline session still sees skills installed
globally for the user running it, because the data home is shared; record that limit when it matters.
