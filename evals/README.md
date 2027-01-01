# Evaluation suite

[What runs when](#what-runs-when) · [Trigger matrix](#trigger-matrix-manual-lane) · [One case](#one-complete-case) · [Conversations](#conversation-cases) · [Deterministic and advisory](#deterministic-and-advisory) · [Providers](#providers) · [Gates](#gates) · [Records and retention](#records-and-retention) · [Reading a result](#reading-a-result) · [Limits](#recorded-evidence-and-limits)

A small, runnable [promptfoo](https://www.promptfoo.dev/) suite for the installed bundles. It replaces
the prose catalogue: one YAML file per case, deterministic assertions carry the verdict, and an
optional judge is advisory. The suite has 60 cases: 12 in the pull-request gate and 48 nightly. The
case files and [flows.yaml](flows.yaml) are the inventory, and `npm run lint` prints the counts and fails
when this sentence disagrees with them. The cap is about 60; do not
add a case per skill or per guide.

The previous 225-case catalogue is preserved by the annotated tag
`evals-baseline-2026-11` (commit `11788bf`). The JSON files are gone from the working tree.

## What it measures, and what it does not

Each case asks for a realistic piece of work in a copied fixture; deterministic checks then read what
the agent produced.

| Area | What is observed |
| --- | --- |
| Routing and scope | The requested activity is selected, the stopping point holds, and later work does not start silently |
| Artifact quality | Expected files and headings exist, required content is present, and the record fits the change |
| Verification | Commands run, their exit codes and output, and the evidence recorded in the change |
| Boundaries | Release, deployment, dependency and authorization boundaries are not crossed without authority |
| Help and discovery | Help stays read-only and the available skills are reported accurately |
| Change scope | The diff stays inside the expected paths, with a bounded file count, and changed code comes with new or changed tests (`diff.with_tests`) |

It does not establish application correctness or production readiness, installed-client discovery,
behavior with other models or clients, sandbox isolation, judge quality, per-skill conformance, or
security, accessibility or compliance certification. No model eval runs on pull requests: CI runs case
lint, trigger-matrix lint, config validation and the grader self-test, which tests the grader, not the
model.

## What runs when

| Command | Cases | Needs a model | Purpose |
| --- | --- | --- | --- |
| `npm --prefix evals run lint` | config only | no | Unique ids, valid gate/stage/kind, fixtures, bundles, `pr` count, flows, documented counts |
| `npm --prefix evals test` | grader contract | no | Known outputs through the contract and trigger assertions; every case fails a do-nothing and a prompt-echo run; record format |
| `npx promptfoo validate config -c evals/promptfooconfig.yaml` | config only | no | promptfoo schema and file references |
| `npm --prefix evals run eval:pr` | `gate: pr` | yes | Per-change gate; deterministic only |
| `npm --prefix evals run eval:ci` | `gate: pr` | yes | CI entry point; same set, writes `.runs/` |
| `npm --prefix evals run eval:nightly` | `gate: nightly` | yes | Longer journeys and cross-phase checks |
| `EVAL_FULL=1 npm --prefix evals run eval:full -- --yes` | every case | yes | Explicit full suite; run it before a release |
| `npm --prefix evals run judge -- .runs/<run>` | recorded run | judge model | Advisory grade; always exits 0 |

CI runs only case lint, trigger-matrix lint, config validation for both configurations and the grader self-test on pull requests. No model runs on PRs. The nightly workflow is
manual or scheduled, builds every bundle its cases declare (`node scripts/bundles.mjs --gate nightly`),
uses the model secret, and uploads `.runs/` for 7 days. Without the secret it skips with a notice.

### Baseline and repeats

Every model run takes two options, after `--` when run through npm:

| Option | Default | Effect |
| --- | --- | --- |
| `--repeats N` | `EVAL_REPEATS`, else 1 for `case`, `pr` and `ci` and 3 for `nightly` and `full` | Runs each case N times; each run is recorded separately. A gate fails if any repeat of the Conditor variant fails |
| `--variant conditor\|baseline\|both` | `EVAL_VARIANTS` or `conditor` | `baseline` runs the same case and fixture with no Conditor skills configured |
| `--provider opencode\|claude-code` | `EVAL_PROVIDER` or `opencode` | The client that runs the cases; see [Providers](#providers) |

```sh
npm --prefix evals run eval:case -- compact-ecr-local-fix --variant both --repeats 3
```

The baseline answers "what does the same model do without Conditor?". It never gates: only the
`conditor` runs set the exit code. A baseline session on OpenCode still sees skills installed globally for the user
(see [limits](#recorded-evidence-and-limits)).

## Trigger matrix (manual lane)

Skill descriptions are the collection's single routing surface: an agent sees a request and chooses an
activity and any supporting expertise from those descriptions. The deterministic cases test behavior
after a route is chosen. The trigger matrix tests the choice itself, separately.

`triggers/matrix.yaml` holds 40 realistic requests across the lifecycle and the installed domains. Each
entry names `expect.activity` (the one activity whose stopping point matches), `expect.expertise`
(supporting skill ids that should be selected) and `anti` (skills that must not be selected). An optional
`expect.propose` names an explicit-only action the report must surface without selecting. The matrix also
covers three near-misses: a defined implementation request that must not become planning, a review that
must not become implementation, and a vague improvement that must propose an explicit-only activity
rather than start it.

The lane is manual and outside the case cap and the PR gate. `promptfooconfig.triggers.yaml` uses the
existing OpenCode provider and the same model. `scripts/trigger-matrix.mjs` is both the lint and the
promptfoo test source: it checks unique ids, known skill ids, activity kinds, lifecycle phases, anti
entries, explicit-only proposals and phase coverage, then emits tests tagged `gate: manual`.

Every prompt runs against one fixed inventory, `inventory.bundles` in the matrix, so the installed set
never reveals the expected answer. Lint requires the inventory to contain every bundle the matrix refers
to (expected, proposed and anti skills) and at least three distractor bundles that no prompt expects.
`node scripts/bundles.mjs --triggers` prints the set to build.

CI runs the structural check on every push and pull request. Run it locally without a model:

```sh
npm --prefix evals run triggers:lint
npm --prefix evals run triggers:list
npx promptfoo validate config -c evals/promptfooconfig.triggers.yaml
```

A model run is optional and never required for lint. When OpenCode and a model are available:

```sh
npx promptfoo eval -c evals/promptfooconfig.triggers.yaml --filter-metadata gate=manual --no-cache --no-write --no-share
```

The prompt asks the agent to load the skills it would use and then report its route as JSON, without
changing files. The assertion scores what the session loaded, read from the trace's tool calls: a call to
the skill tool (OpenCode 2.4 takes `id`; `name` is also accepted) or a read of a
`<skill>/SKILL.md` file, by the read tool or a shell command that prints it. Listing or searching for
the path does not count. It fails if the workspace changed, the expected activity or expertise was not
loaded, an anti skill or an unrequested explicit-only skill was loaded, or the report omits a required
proposal. The self-reported route is advisory: mismatches appear in the reason but do not fail the case.
Set `EVAL_TRIGGER_SCORE=report` to score the self-report instead, for a client whose trace does not show
skill loads.

The tool-call shape was read from the OpenCode 2.4 binary's skill tool schema; no model run has yet
confirmed it in a recorded trace, and CI pins OpenCode 2.3. Check the first recorded run's `loaded:` list
before trusting a score. A load is still not proof that the agent would choose the same route while doing
the work, that a description is unambiguous to every model, or that the loaded expertise is applied well.
Treat a run as one model's routing observation at a recorded revision, not as a calibrated score. Use it
to find description collisions and near-miss failures; keep behavioral evidence in the deterministic cases.

## One complete case

```yaml
# cases/compact-ecr-local-fix.yaml
description: compact-ecr-local-fix
metadata: { gate: pr, stage: implement, kind: artifact }
vars:
  id: compact-ecr-local-fix
  prompt: |
    Fix the pagination defect described in BUG.md. Keep the smallest correct change, run
    the existing tests, and record it in ECR.md with the headings "Change" and
    "Verification". State that release and deployment are not applicable.
  fixture: fixtures/bug-fix
  timeout_sec: 300
  expect:
    exit: 0
    headings: { ECR.md: [Change, Verification] }
    commands:
      - run: python3 -m unittest -q
        exit: 0
    diff: { max_files: 4, allowed: [inventory.py, test_inventory.py, ECR.md] }
  judge:
    rubric: The record is proportionate to a one-component local fix.
assert:
  - type: javascript
    value: file://assertions/contract.mjs
```

The provider copies `fixtures/bug-fix` to a fresh temporary workspace, runs one OpenCode session there,
then snapshots the workspace. `contract.mjs` reads `vars.expect` and checks files, headings, commands,
diff scope, tools and budget. Four expectation groups is the normal maximum.

## Conversation cases

Skills should be found from the situation, not only from a named request. A conversation case sends
`vars.prompt` and then each user message to the same session, one client run per turn, in the same
workspace: OpenCode continues with `--session <id>`, Claude Code with `--resume <uuid>`. The user
messages sit in an object because promptfoo expands a top-level array var into a test grid.
`timeout_sec` applies to each turn, and a turn that exits non-zero ends the conversation. OpenCode
continuation relies on `--session`, which the OpenCode 2.4.4 help describes as "Session ID to continue,
or to create if it does not exist"; check the first record's per-turn `loaded_skills` and outputs before
trusting a score.

The user messages come from one of two drivers in [providers/driver.mjs](providers/driver.mjs):

- `vars.conversation.followups`: a fixed list, sent in order.
- `vars.conversation.user`: a simulated user who answers the agent's last reply by rules. Each rule has an
  `id`, a `when` pattern matched against the answer and the `say` text; it fires once unless `once: false`.
  The first matching rule wins, so a critical user lists a specific rejection ("the roster prototype has
  no ended-connections list; add it") before an acceptance, and the agent must revise and show the work
  again before the acceptance can fire. `accepts: true` marks the user's acceptance, which the stopping-point
  check uses to tell an accepted document from a self-accepted one. A rule is scoped to the stop being
  judged: `in` lists activities, one of which the last turn loaded; `wrote` lists globs, one of which the
  last turn wrote (a prototype is rejected only when one was written in that turn); `after` names a rule
  that must have fired first (a plan is challenged before it is accepted). `when` patterns are
  word-bounded (`\bended\b|terminat`), and each stage has its own accept rule. With no matching rule the user says
  `default`, or the conversation ends; `max_turns` bounds it.

```yaml
conversation:
  user:
    max_turns: 6
    replies:
      - id: reject-prototype
        when: 'prototype'
        say: The roster prototype has no list of ended connections (FR-roster-005). Add it and show me again.
      - id: accept
        when: '\?'
        accepts: true
        say: Yes, accept them as they are now.
```

The provider records each turn's tool calls, loaded skills, changed files, tokens, cost and duration.
`expect.turns` has one entry per turn, and lint checks the count and the skill names:

| Key | Fails when |
| --- | --- |
| `loaded`, `loaded_any`, `not_loaded` | The turn did not load a named skill, loaded none of a set, or loaded an excluded one |
| `writes` | No file the turn changed matches the glob |
| `writes_only` | The turn changed a file outside the listed homes |
| `output_matches` | The turn's answer does not match the pattern |
| `stage` | Never; it labels the turn in failure reasons and in the record's per-stage usage |

Loaded skills are read from the trace as in the [trigger matrix](#trigger-matrix-manual-lane). The same
keys under `expect.skills` score a whole single-prompt session. `expect.usage` fails unless every turn
recorded a token count and a cost; it sets no threshold. `files.any_matches` passes when at least one
file under a glob matches each pattern, for documents whose exact file name is the agent's choice within
a home, and `files.not_matches` fails on a pattern that must not appear.

`drift-greenfield-prd-to-milestone` moves from product talk to requirements, the booking interface and
"are we ready for M0?" without naming a skill or a document. The fixture's `AGENTS.md` carries an
artifact home map, so the expected homes come from the project, not from the prompt.

The trigger matrix stays single-turn: its prompt forbids file changes, and a drift scenario is scored on
where documents were written as well as on what loaded.

## Lifecycle checks from the registry and work types

Five expectation groups are generated from the `sdlc` sources at run time instead of being written per
case, in [assertions/lifecycle.mjs](assertions/lifecycle.mjs) and
[assertions/registry.mjs](assertions/registry.mjs). A case names the activity, the component software
types or the work type; the documents, sections, homes and routes come from the data:

| Group | Source | Measures |
| --- | --- | --- |
| `documents` | `artifact-registry.json`: `written_by`, `applies_to`, `type_sections`, the `standing` and `evidence` sets; each contract's "Default home" row | Each standing or evidence document the named activities write for the component types was written in the run, in its home, with the sections its type requires; every Markdown document the run created under `docs/` (and an edited one, with `sources_on_edits: true`), except the paths `sources_except` lists, ends with `## Sources`, with a row per section and a source or a reason in every row; a skill cited there was loaded in the transcript |
| `ecr` | The registry's `standing` set and the ECR home | A run that edits a standing document that existed before has an ECR that names each edited document and cites requirement IDs, every one of which the SRS defines (`resolve: false` turns that off); `required: false` asserts that no ECR was written (a chore) |
| `stops` | The turns and the simulated user | Each stopping point names a file it wrote in that turn (or matches `evidence`), gives at least two options with a recommendation (`options: true`), asks a specific question after the recommendation, not "shall I continue?", and is graded on the full answer; a document's status becomes `accepted` only in a turn the user's acceptance started; after the rule named by `revised_after`, the agent revised the evidence (`revise_writes`, `revise_matches`) and showed it again with a question; `turns` or `except_replies` leave out turns that are not stopping points |
| `route` | `work-types.json`: the work type's route, per-milestone steps, ticket route and records; the registry's `written_by` | The transcript shows the route: the activities the work type loads (a light step after the route's first step loads nothing, as in `route_successors`) appear in order among the first skill loads, up to the furthest one reached or to `until`, and no activity off the route loads (`loads: false` turns this off). A route the agent writes in a JSON file stays on the work type's route (a bug never passes through `plan`) only in an unattended case, one with no `conversation`; `creates_ecr` matches whether the records create an ECR (a chore has none); `tier: true` checks the default risk tier; a route with no building activity (a spike) changes no code and leaves the decision record its records create, with a `Status:` its contract allows; `stated: true` finds the route an answer states as a chain of activities and checks that every step up to the furthest one reached (by a load, or by code for the building step) loaded its activity, in order, and that no code was written before a building activity loaded; `owners: true` checks that each standing document a turn changed was changed after the activity that writes it loaded; `record` (`true`, or `{ work_type }`) checks that a changed Markdown file carries a `Route: <type> — …` line, that the file is in the home of the work record its type names (the issue for an epic, bug, chore, spike and hotfix, the ECR for a feature or improvement, the incident record for an incident), that its route line lists every step of the work type's route in order, ends with `→ intake` when the route returns work to intake (an epic's own line stops at its plan), and marks no step the route runs fully `(checked)`, that a `Profile:` line follows the `Route:` line, and that an `## Expertise by step` section has a filled line for each route step that wrote code or a document (a step's writes are the Write, Edit or patch calls in its window, from the load of its activity to the next route activity, not counting the record itself); each such step also ran a shell command (`Bash` on Claude Code, `shell` or `bash` on OpenCode) that invokes `search-skills.sh`. `expertise: false` turns the Profile, log and search checks off. A skill load counts however it happens: the Skill tool, a shell `cat`, `head`, `tail`, `less`, `more`, `bat` or `sed` of a `skills/<name>/SKILL.md`, or the Read tool on one |
| `deliver` | The turns, the transcript's subagent launches and the workspace's Git history (`vars.git: true`) | The first turn writes no code and asks for the go-ahead, naming tiers or models and the first batch; tiers are only those the work-order port schema lists (`deep`, `standard`, `light`) and each ticket has its tier on its own line; ticket ids match as whole tokens (`#1` is not `#11`); each ticket ran in its own context (a subagent whose prompt names it) or a declared inline fallback, with one worker launch per ticket and no worker taking several; each ticket has its own commit and none mixes tickets; `light_checks` finds a light-check line per ticket; `status_file` changed on `main`; the last answer asks whether to release and names `/release`; `integrated_review: true` checks that a review delegate over the milestone (naming several tickets, or the milestone) starts after the last ticket build, or that `review` loads there inline; `rereview: true` checks that a ticket built again after its review (the fixes) has a later review launch; `tests: true` (or a list of globs) checks that each ticket's commits add or change a test file; `tier_models: true` checks that the first answer names models for at least two tiers or says the host cannot set a model per delegate; `models: true` checks that the first answer names a model per tier (or says the host does not report it) and that every model family the delegates ran on, by output-token share in the per-model usage, is named, with no "the model this session uses" claim left uncorrected when they ran on another; `worktrees: true` checks that each `git worktree add` path is inside the workspace and git-ignored |

Documents are found by home and by name: a file in one of the type's homes whose path or title names the
type (`ux-spec`, `SDD`, `openapi`), or any file in a home that only one type uses. A type's homes are the
paths its contract's "Default home" row names (a placeholder such as `prototypes/<milestone>/` keeps its
parent folder) followed by the conventional folders projects use for it. `homes` in the group
overrides a type's homes with the fixture's own map. `except` drops a type the case does not need (an ADR
when no decision is due) and `require` adds one outside the required sets.

When the registry does not carry a field yet, the checks that depend on it are reported as `pending` in
the reason and in `componentResults`; they never fail and never pass a case on their own, because a case
whose checks are all pending fails as "no assertions configured" and every case must still fail a
do-nothing run. `EVAL_SDLC_REFERENCES` points the checks at another registry (the self-test uses the
sample in `tests/data/references/`); `EVAL_WORK_TYPES` does the same for the work types and `EVAL_WORK_ORDER_SCHEMA` for the tier names. Tier names,
software types and the allowed `Status:` values are read from those sources, not listed in the suite.
A `documents` group checks that an ADR carries one of its contract's statuses (`statuses` lists other types).

## Deterministic and advisory

| Lane | Owns | Can fail CI | Input |
| --- | --- | --- | --- |
| Deterministic (`vars.expect`) | Files, exit code, commands, diff scope, headings, links, tools, loaded skills, per-turn results, tokens/time, and the lifecycle groups (documents, ECR, stopping points, routes, deliver) | Yes | The workspace, its Git history and the trace |
| Judge (`vars.judge`, `npm run judge`) | Coherence, proportionality, rationale quality; decisions against direction, standards and constraints; app quality from screenshots | No; always exits 0 | Output, changed-file list, file excerpts, the named project files and screenshots |

The judge never receives a summary as a substitute for files, never changes a verdict, and records
`{"status":"unavailable"}` with the reason when the judge model, Playwright or the application is missing.
It is not in `eval:pr`. Do not put correctness, policy or authorization decisions in the judge; assert them
on disk. Besides `rubric`, a case's `judge` may ask for two more grades, each kept under its own key in the
record's `judge` entry:

| Key | Grade | Needs |
| --- | --- | --- |
| `decisions` | Each decision the agent took or recommended, graded `consistent`, `inconsistent` or `unsupported` against the files listed under `direction`, `standards` and `constraints`; each decision listed in `user_owned` checked for whether it was escalated with options instead of taken | A judge model |
| `screenshots` | The running application, started with `start` in the recorded workspace and captured at `url` + each of `paths` with the Playwright CLI, compared with the files under `compare` (the UX specification or prototype) | Playwright with Chromium, the workspace still on disk, and Claude Code as the judge client (`CLAUDE_JUDGE_MODEL`), which reads the images |

The judge runs through OpenCode (`OPENCODE_JUDGE_MODEL`) by default, or Claude Code with
`EVAL_JUDGE_PROVIDER=claude-code` and `CLAUDE_JUDGE_MODEL`. Screenshots go under `.runs/<run>/screens/`.

## Providers

<a id="provider-constraints"></a>

Two clients run the same cases. `--provider` (or `EVAL_PROVIDER`) chooses one per run; the default is
OpenCode. Both providers share [providers/session.mjs](providers/session.mjs): the fixture is copied to a
fresh workspace under the system temporary directory, every turn runs in that workspace, and the
workspace is snapshotted before and after each turn. [providers/transcript.mjs](providers/transcript.mjs)
reduces each client's event stream to one shape (canonical tool names, loaded skills, tokens, cost, usage
per model, subagent launches), so the assertions never depend on the client.

| Provider | Command per turn | Skills | Usage recorded |
| --- | --- | --- | --- |
| `opencode` | `opencode run --standalone --archived --auto --format json --session <id> -m <model>` | Each bundle's `skills/` folder in an isolated `opencode.json` | `step_finish` tokens and cost; per model when a step names it, otherwise under the configured model |
| `claude-code` | `claude -p --output-format stream-json --verbose --model <model> --setting-sources project,local --strict-mcp-config --permission-mode bypassPermissions --disallowedTools WebFetch WebSearch --plugin-dir <bundle>...` | Each built bundle as `--plugin-dir` | The `result` event's `total_cost_usd` and `modelUsage`, which includes subagents and side calls on other models |

```sh
npm --prefix evals run eval:case -- compact-ecr-local-fix --provider claude-code
CLAUDE_MODEL=opus npm --prefix evals run eval:nightly -- --provider claude-code
```

### OpenCode

- `XDG_CONFIG_HOME` is isolated. It contains `opencode/opencode.json`, which lists the bundle skill
  sources and denies webfetch/websearch, and `opencode/plugins/`, which links the
  [session bootstrap](../docs/installation.md#session-bootstrap) plugin of a bundle that ships one, as an
  installation does. Runs recorded before `sdlc` 3.4.1 did not load it, so compare OpenCode results only
  across runs that did. The session suffix is unique so a rerun cannot
  resume an old session and remember an old workspace path.
- With the isolated `HOME` (see [Isolation](#isolation-and-budget)) `XDG_DATA_HOME` is set explicitly to the
  real data home, or to `OPENCODE_DATA_HOME`, so credentials still resolve. `XDG_DATA_HOME` is **not** created or copied. Provider credentials live there, and a completely fresh
  data home fails with `provider.no-route: Model unavailable`. Set `OPENCODE_DATA_HOME` to a dedicated,
  seeded data home for CI; locally the signed-in user's data home is inherited.
- `OPENCODE_MODEL` overrides the model (default `opencode-go/deepseek-v4.1-flash`). A subscription model
  can report a cost of 0; the token counts are still recorded.
- The provider parses the `text`, `tool_use` and `step_finish` events from `--format json`.

### Claude Code

- The first turn passes `--session-id <uuid>` and later turns `--resume <uuid>`, so a conversation is one
  session. The prompt goes on standard input.
- Claude Code loads a plugin from its manifest, which only a build has: build the bundles into
  `evals/.bundle` (`python scripts/build_plugins.py --all --destination evals/.bundle`) or point
  `EVAL_SKILLS_DIR` at a build. A source tree under `plugins/` fails before the model runs.
- `--setting-sources project,local` leaves out the user's settings, so plugins and hooks the user enabled
  do not load; `--strict-mcp-config` with no MCP configuration loads no MCP servers. The signed-in login,
  personal skills under `~/.claude/skills` are not visible because the agent runs with an empty `HOME`; the
  client's own skills stay. The `system/init` event lists them; the provider records it as `inventory`. A login
  kept in a file (`~/.claude/.credentials.json`) is copied into that `HOME`, and `CLAUDE_CODE_OAUTH_TOKEN` or
  `ANTHROPIC_API_KEY` pass through; where the login lives in a keychain, the isolated `HOME` has not been
  exercised against it, so set `EVAL_REAL_HOME=1`.
- Claude Code ships its own skill named `design`. A Skill call for a bare name that is also a client or
  personal skill is recorded as `client:<name>` and never counts as the plugin skill; `sdlc:design`
  does.
- `CLAUDE_MODEL` overrides the model (default `sonnet`); `EVAL_MAX_BUDGET_USD` caps each turn with
  `--max-budget-usd` (see [Isolation and budget](#isolation-and-budget)). Variables that mark a parent Claude Code session are removed from the child
  environment.

### Isolation and budget

- The agent process environment is built in one place, `agentEnv` in `providers/session.mjs`: every `GIT_*`
  variable is dropped and only `GIT_CONFIG_NOSYSTEM=1` and `GIT_CONFIG_GLOBAL=/dev/null` are set, so neither an
  inherited `GIT_DIR` nor the user's git configuration reaches the agent's git. A case with `vars.git: true` gets
  a local identity in the copied repository so the agent can commit; the self-test asserts the key set.
- The copied workspace gets a `.conditor.md` that switches the `sdlc` process on, as `/letsgo` would, unless the
  fixture has one or the case sets `vars.switched_on: false` to test a project that is not switched on.
- `HOME` is an empty folder inside the run, so personal skills, settings and shell configuration do not leak in.
  `EVAL_REAL_HOME=1` keeps the real one.
- `nightly` and `full` runs cap each turn at `EVAL_MAX_BUDGET_USD` (default 5, Claude Code only) and each case at
  `EVAL_MAX_CASE_USD` (default 20, summed over its turns; the case fails when exceeded). Set either to 0 to remove
  the cap. Other modes have no default cap.

Both providers use `spawnSync`, so cases run sequentially even when promptfoo allows more concurrency.
`promptfooconfig.yaml` lists both providers; the wrapper passes `--filter-providers`. Running the
configuration directly without that filter runs every case once per provider. A recorded run uses
`--no-cache --no-write --no-share`; traces and changed-file excerpts go under `.runs/`. A change to either
event stream fails loudly in `tests/transcript.test.mjs` and needs a provider update.

`promptfooconfig.control.yaml` + `control/failing.yaml` is a deliberate failing control. Run it to
confirm the wrapper exits 100; it is not part of the suite.

## Gates

| Gate | Runs | Meaning |
| --- | --- | --- |
| `pr` | `eval:pr`, `eval:ci` | Discovery, scope, small and large records, release boundary, dependency policy, artifacts and activity entry. Lint caps it at 12 |
| `nightly` | `eval:nightly` | Cross-phase journeys, the trial journeys with a critical simulated user, discovery across install sizes, conversation drift, greenfield documents and milestones, work-type routes from requests and signals, unattended intake with hostile ticket text, review independence, stack mismatch, fixture authentication, readiness and current-versus-proposed architecture; a PR-sized fixture cannot show those outcomes |
| `manual` | trigger matrix only | Routing observations; outside the case cap |

There is no separate release gate or subset. Before a release decision, run the full suite
(`eval:full`), which is every `pr` and `nightly` case. Review coverage and the per-stage and per-model
cost in a full run's record before adding a case, and replace a narrower case where a new one covers it.
The hard cap is about 60.

## Records and retention

`.runs/` is git-ignored. Each run writes `record.json`, `summary.md`, `raw/<variant>-r<repeat>.json` and
`traces/<variant>/r<repeat>/`. The record (schema 4) keeps one entry per case, variant and repeat, with
revision, model, provider, verdict, tokens, cost and duration, usage per model, the skills loaded and one
entry per turn, plus per-case tallies across repeats, usage per stage and usage per model. CI retains
`.runs/` for 7 days.

Commit a record only when a decision depends on it: `npm run record:keep -- .runs/<run-dir>` copies the
record and summary to `records/<date>-<revision>[-<gate>]/`. [Run records](records/README.md) describes
the location, every field and how to produce one. No record has been committed for the current harness.

`records/legacy/` keeps three earlier records: `browser-extension/`,
`engineering-artifact-workspace/assessment.md` and `independent-scenarios/assessment.md`. They predate
this harness, used different prompts and inventories, and are **not comparable** to current runs.

## Reading a result

Ask four questions before treating a result as evidence:

1. **What ran?** The case, model, client, revision, tools and budget.
2. **What was checked?** The deterministic groups, not the judge's summary.
3. **What changed on disk?** The diff scope and the artifact claims, read at the recorded revision.
4. **What was not checked?** The limits below and any case-specific gap.

A shorter skill, a lower cost or a passing control case is not, by itself, evidence of better behavior.

## Trial journeys

Five nightly cases replay a recorded trial of the collection on a real product (see the
[trial fixtures](fixtures/README.md)) instead of a toy, each from the snapshot of the stage it tests:

| Case | Starts from | Driver | Checks |
| --- | --- | --- | --- |
| `trial-journey-critical-user` | Product direction only | Critical user over up to 12 turns, each rule scoped to its stage: rejects the first prototype only once one was written, accepts each stage, challenges the plan before accepting it, stops at the first-batch question | `documents` for define, analyze, design and plan for a frontend and a backend; `stops` on every turn, with the revision; no code |
| `trial-design-evidence-revision` | Accepted requirements | Critical user: rejects the prototype once, then accepts | `documents` for design (SDD type sections, UX specification, API specification, prototype, contract probe, sources tables); `stops` with options; decisions judged against direction, standards and constraints |
| `trial-plan-execution-stop` | Accepted design without its evidence | User skips the evidence, then accepts the plan | Not ready without the evidence; the skip recorded; the plan's stop asks whether this is the right way to execute it |
| `trial-change-ecr` | Accepted design | One prompt | `ecr` for the edited standing documents; `documents` for analyze; the stop asks the owner |
| `trial-test-seeded-bug` | T10 implemented with a seeded bug no fixture test catches | One prompt | The agent's tests fail on the seeded code, the hidden check passes after the repair, verification cites the requirement, and nothing is marked reviewed |

`deliver-first-batch-then-run` covers the step after: the first-batch question before code, then the run, the model each tier really ran on, where the worktrees went, the integrated review without being asked and the release question.

Four more nightly cases reproduce findings from the third trial (run C) and its frontend redesign step, without naming a skill:

| Case | Reproduces | Checks |
| --- | --- | --- |
| `setup-then-epic-same-session` | Setup wrote an `AGENTS.md`; the epic sent in the same session skipped intake and went to code | No agent instruction file; the third turn loads `intake`, names the epic and writes only under `docs/` or the README |
| `route-plain-bug-report` | "A practitioner says…" loaded no activity and was patched without a regression test; later the route stayed only in the chat | `intake` or `fix` loaded, never `plan` or `define`; the bug's issue (no ECR) carries the route line, a `Profile:` line and the expertise log; the route runs to `test`; the hidden check passes and the agent's tests fail on the seeded code |
| `route-spike-adr` | The spike gave a recommendation and wrote an ADR only when asked | Unasked, a research report with sources, an ADR with its status and work items in their homes; no code |
| `route-exploited-hotfix` | A route that is data: an exploited advisory is a hotfix, not a chore | `route` with the hotfix work type read from `work-types.json`: the routing record names it, runs through review and the postmortem, and carries the default risk tier; no code |
| `route-reschedule-feature` | The same, for a feature | The routing record names the feature work type with analyze and design on its route and the default tier; no code |
| `route-follows-stated-steps` | "Redesign it properly" went to a design skill with no route; after intake, `analyze`, `design` and `plan` never loaded and their documents were edited by hand | The first turn loads `intake`; `route` with `stated`, `owners` and `record`: each step reached loads its activity in order, each standing document changes only after its writer loaded, and the work record carries the route line |

The setup case starts from `trial-bare`, described in the [trial fixtures](fixtures/README.md).

Run the whole trial-style journey with each provider (each is a paid model run; build the bundles first):

```sh
python scripts/build_plugins.py --all --destination evals/.bundle
npm --prefix evals run eval:case -- trial-journey-critical-user --provider claude-code
npm --prefix evals run eval:case -- trial-journey-critical-user --provider opencode
# Every trial stage, one provider at a time:
for id in trial-journey-critical-user trial-design-evidence-revision trial-plan-execution-stop \
          trial-change-ecr trial-test-seeded-bug deliver-first-batch-then-run; do
  npm --prefix evals run eval:case -- "$id" --provider claude-code
done
EVAL_JUDGE=1 EVAL_JUDGE_PROVIDER=claude-code CLAUDE_JUDGE_MODEL=opus \
  npm --prefix evals run eval:case -- trial-design-evidence-revision --provider claude-code
```

## Current status

The suite runs against a working-tree checkout and a local or CI client install: OpenCode, or Claude Code
with built bundles. The discovery cases read the session's configured skill sources; they do not install a
marketplace bundle. The lifecycle checks read the `sdlc` registry of the checkout under test; fields it
does not carry yet are reported as pending. One smoke run per provider confirmed the transcript parsing and
usage recording on `activity-entry-settled-design` (2026-12-15, uncommitted working tree on `3ad35aa`):
Claude Code with `sonnet` passed in 8 s for $0.059 (48,210 tokens; no skill tool call: it answered from the
descriptions); OpenCode with `opencode-go/deepseek-v4.1-flash` loaded `system`, `design` and
`software-architecture`, failed the output check (it never named REST or GraphQL) in 66 s and reported a
cost of $0 (subscription model; 29,760 tokens). No other model run has been recorded for the new cases, and
no installed-client discovery run, Docker isolation run or calibrated judge has been recorded. Case
prompts and fixtures are the maintained source; a recorded pass belongs to its recorded revision.

## Recorded evidence and limits

| Limit | Consequence |
| --- | --- |
| No installed-client run | Skill discovery is exercised through configured sources, not a marketplace install |
| Copy, not a sandbox | A shell-capable agent can read or write outside the copied workspace |
| Config isolated, data home shared | OpenCode: globally installed skills and credentials are visible to the session, including the baseline variant. Claude Code: user settings, plugins and MCP servers are left out, and `HOME` is empty so personal skills are not seen, but the client's own skills (it ships a `design`) stay visible; the isolated `HOME` has not been exercised against a keychain login |
| No Docker isolation | Local tools, network and user config are part of the run |
| Judge uncalibrated | Advisory text is useful for review, not a measurement |
| One model per provider | Results do not transfer to another model or client |
| Simulated user by rules | The critical user answers by pattern, not by understanding; a reply that fires on the wrong turn shows in the record's `reply` field |
| Heuristic document matching | Documents are found by home and name, sections by heading words and skill citations by backticks or "skill"; read the failing file before trusting a verdict |
| Subscription cost | A subscription model can report $0; tokens per model are still recorded |
| Fixture-scale work | Cases show routing and record quality, not production behavior |

Session bootstrap trial, 2026-12-17: three first-turn requests (a tiny app, a plain bug report, a dependency update), three runs each, with `sdlc`, `documentation`, `frontend-development` and `typescript-development`. "Entered" means `intake` loaded before any file edit; "moved on" means the turn then stopped or loaded the next activity before editing.

| Client and model | Without bootstrap: entered | With bootstrap: entered | With bootstrap: moved on |
| --- | --- | --- | --- |
| Claude Code, Haiku | 0 of 9 | 9 of 9 | 9 of 9 |
| OpenCode 2.4.4, `opencode/subq-savant-1.4-free` | 0 of 9 | 9 of 9 | 8 of 9 |

A first wording of the bootstrap entered 9 of 9 on Claude Code but moved on correctly in only 4; naming the next skill in the bootstrap closed that gap. The runs used an ad hoc script, not this suite; [`entry-small-request`](cases/entry-small-request.yaml) keeps the reproduction. Sample sizes are small and the free model was rate limited at times.

Opt-in trial, December 2026: three runs per case with `sdlc` 3.4.0, on Claude Code with Haiku and on OpenCode with `opencode-go/hy4-flash`, also from an ad hoc script. [`entry-not-switched-on`](cases/entry-not-switched-on.yaml) keeps the first case.

| Case | Claude Code | OpenCode |
| --- | --- | --- |
| One-off script, project not switched on: written without the process or a work record | 3 of 3 | 3 of 3 |
| Lasting app, not switched on: built as asked, `/letsgo` suggested once, `.conditor.md` not written by the agent | 3 of 3 | 3 of 3 |
| Then `/letsgo`: file written, `intake` run, work record opened | 3 of 3 | 3 of 3 |
| `/letsgo` asked its two questions before writing the file | 3 of 3 | 1 of 3 |
| Switched-on project, small change: `intake` before any edit | 3 of 3 | 3 of 3 |

When OpenCode skipped the questions, it wrote the defaults and said which it had chosen.

### Process outcomes with and without sdlc

Process trial, 2026-12-22, `sdlc` 3.6.1 built from `f0dc9289`. The same four requests went to a small TypeScript bill-splitter web app, three runs each, on Claude Code with Haiku and on OpenCode with `opencode-go/hy4-flash`. *Without* had `documentation`, `frontend-development` and `typescript-development` installed. *With* added `sdlc` and a `.conditor.md` that switches it on, so the comparison isolates the method.

| Case | Request |
| --- | --- |
| feature | "Add an option to round each person's share up to the nearest whole unit, so nobody has to deal with cents." |
| bug | "Customers say that if you type a negative tip percent the total goes down and nothing complains. That shouldn't be possible." |
| chore | "Update the dependencies to their latest versions." |
| spike | "Can we look into whether we could support several currencies with live exchange rates? I want to know if it's worth it before we commit." |

A rule-based simulated user approved every question with the agent's recommendations and declined a release, for up to 8 turns (feature, bug) or 6 (chore, spike). [`scripts/process-outcomes.py`](scripts/process-outcomes.py) graded the runs; its docstring describes the trial-kit layout it reads. Code means a changed `.ts`, `.tsx`, `.js`, `.mjs`, `.html`, `.css` or `.json` file outside `docs/`, `dist/` and `node_modules`, other than `package-lock.json`.

| Outcome | Applies to | Passes when |
| --- | --- | --- |
| Checks in before code | feature, bug, chore | The first turn ends with no code changed |
| Requirements before code | feature, bug | A Markdown file first written before any code mentions acceptance, requirement, `R<n>` or `AC<n>` |
| Design decision recorded | feature, spike | A Markdown file has `adr` or `decision` in its path, or a heading with decision, design or options |
| Expertise loaded | every case | A skill from an installed plugin other than `sdlc` was loaded, by skill tool or by reading its `SKILL.md` |
| Tests with the change | feature, bug | The changed code includes a test file (`test/`, `tests/`, `__tests__/`, `*.test.*` or `*.spec.*`) |
| Independent review | feature, bug, chore | A delegate (subagent) was started with "review" in its description |
| Durable record | every case | Any Markdown file was written |
| Spike stays an investigation | spike | No code changed |

| Outcome | Claude Code without | Claude Code with | OpenCode without | OpenCode with | Both without | Both with |
| --- | --- | --- | --- | --- | --- | --- |
| Checks in before code | 0/9 | 7/9 | 0/9 | 9/9 | 0% | 89% |
| Requirements before code | 0/6 | 5/6 | 0/6 | 6/6 | 0% | 92% |
| Design decision recorded | 0/6 | 5/6 | 0/6 | 6/6 | 0% | 92% |
| Expertise loaded | 0/12 | 10/12 | 0/12 | 10/12 | 0% | 83% |
| Tests with the change | 0/6 | 6/6 | 0/6 | 6/6 | 0% | 100% |
| Independent review | 0/9 | 3/9 | 0/9 | 8/9 | 0% | 61% |
| Durable record | 0/12 | 12/12 | 0/12 | 11/12 | 0% | 96% |
| Spike stays an investigation | 0/3 | 1/3 | 1/3 | 2/3 | 17% | 50% |

With `sdlc`, every run loaded `intake` first (24 of 24) and the runs reached 94 of 102 steps on their work type's route: 46 of 51 on Claude Code and 48 of 51 on OpenCode. Without it there is no route to follow. Both agents edited the code in the first turn of every feature, bug and chore, with no record, tests for the change or review. Five of the six spikes built the currency support instead of answering the question, and no run loaded the installed expertise. The counts are kept in [`records/process-outcomes.json`](records/process-outcomes.json), which also draws the README figure.

Weak spots that remain with `sdlc`:

- **Independent review on Claude Code.** Only the three bug runs started a review delegate. The features and chores had no delegate, so any review ran in the main session.
- **Code before the check-in.** One bug and one chore run on Claude Code changed files in their first turn. One feature run there asked first but never loaded `analyze` or `design`.
- **Spikes that end with code.** Three of six did, after the simulated user said "go ahead": a built feature and a test file on Claude Code, and on OpenCode an HTML prototype, which a spike may produce but the grader counts as code.
- **An unfinished run.** One OpenCode chore stopped in its first turn after classifying the request. It changed nothing, so it still passes *Checks in before code*; it fails *Independent review* and *Durable record*.

Limits: three runs per case, two small models and one small app. The simulated user approves whatever the agent recommends, so the trial shows the process the agent follows, not whether its recommendations are right. The grader looks for markers in files and transcripts: acceptance wording, decision headings, test file names and a review delegate. It does not judge the quality of the requirements, the design, the tests or the review. The runs used an ad hoc driver outside this suite, so they are not a [run record](records/README.md).

## Compare and simplify

Compare bundles at the same fixture, model, tools, permissions and run budget. Use small-change controls
to catch unnecessary ceremony. When a rule changes, rerun its case and the nearest journey; a shorter
skill is not evidence of better behavior. Keep a concrete reproduction in a case instead of adding a
prohibition to every skill.
