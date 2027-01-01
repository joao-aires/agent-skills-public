# Changelog

Notable changes to the repository and its bundles. This file records unreleased work on `main`; a bundle's release notes belong to its tag. See [release process](docs/maintainer-reference.md#releases).

## Unreleased

### Added

- A *What the evals show* section near the top of the README with a generated `process-outcomes` figure: the same four requests (feature, bug, chore, spike) on Claude Code with Haiku and OpenCode with `hy4-flash`, three runs each, without and with `sdlc`. With `sdlc`, checking in before code went from 0% to 89%, a durable record from 0% to 96%, tests with the change from 0% to 100% and an independent review from 0% to 61%. The counts live in `evals/records/process-outcomes.json`, the grader in `evals/scripts/process-outcomes.py`, and the [evaluation suite](evals/README.md#process-outcomes-with-and-without-sdlc) records the method and limits.
- **`whereami` finds where a project stands**, in `sdlc` 3.8.0, for work that reaches the process halfway. It reads the conversation, documents, work items and code of every system in scope, matches documents by content instead of name, and reports each system's phase, what is off course and what to do next. It writes nothing until the user answers. Then it saves the position in the project record and creates an issue for each separate correction the user accepted; existing documents stay as they are.
  - **The project record** has one place and one format in every project: the project's epic in the tracker, or `docs/issues/project.md`. Its `## Position` holds what is happening now and next, each system's state from requirements to operation, decisions not yet in a document, and corrections. Each step updates its part when it stops, a `project record:` line in `.conditor.md` points to it, and `intake` opens the epic of a new product in the same format.
  - The session audit recognizes steps that `whereami` counted as done from existing work, and expertise lines that name a milestone.
  - `/letsgo` hands over to it when design documents, a plan or decisions already exist. `intake` starts the route at the first step the settled documents do not cover, and `plan` checks the corrections due before each milestone.
  - `setup` also records how the project uses its tracker and wiki: the board, what each status means, how work types are marked and whether agents may move items.
  - Evals: three nightly cases, `whereami-picks-up-plans`, `whereami-half-built` and `whereami-several-systems`, with a fixture each, and a script that checks the project record's place and format.
- **The session audit can be kept with the work**, in `sdlc` 3.7.0. `audit-session.py --write` puts a `## Session audit` section in the work record and replaces an earlier one; `--markdown` prints the same section for a pull request. Without a session it checks the latest one in the current folder. `retro` starts from its report. It still calls no model, and no activity on a route runs it. [Usage](docs/usage.md#audit-a-session) shows the commands.
- **A session audit script**, `skills/system/scripts/audit-session.py` in `sdlc` 3.6.0. It compares a finished Claude Code or OpenCode session with its work record and reports, for each route step, whether the skill loaded before the edits that belong to it, whether the expertise line matches the skills loaded, and where the agent stopped and whether the user answered. You run it yourself: no activity, hook or session text mentions it, and it calls no model, so it adds no tokens to a session. It prints a short summary, with `--verbose` and `--json` for more, and shows only skill names, step names, paths and counts, never message text. [Usage](docs/usage.md#audit-a-session) says how to run it.
- **The `sdlc` process is opt-in for each project**, in `sdlc` 3.4.0. A throwaway script or a quick page stays quick, and the full process starts only when the user asks for it.
  - **`/letsgo`**, a new workflow that only the user starts. It asks the scope (the repository by default, or a parent folder that holds several repositories) and where work records go, writes a `.conditor.md` file there, and hands the work in progress to `intake`. Existing code and notes become inputs. `/letsgo off`, or a `.conditor.md` that says `process: off`, switches a folder off, including a subfolder under a switched-on parent.
  - **The session bootstrap follows the nearest `.conditor.md`**, from the working folder up. In a switched-on folder it sends the session text and turn reminder as before. Elsewhere it sends a short dormant text: no `intake` and no route on the agent's own initiative, expertise skills as usual, a named activity still runs, and one suggestion to type `/letsgo` once the work looks meant to last. The agent never writes the file itself. OpenCode and Pi check on each request and the Claude Code turn hook sends the session text once after a mid-session `/letsgo`; Cursor picks it up in the next session. `CONDITOR_BOOTSTRAP=on` acts as switched on, for automated runs.
  - `intake` puts `setup` first on a route that needs foundations the project lacks, which is common right after `/letsgo`. [Artifact homes](plugins/sdlc/skills/artifacts/references/homes.md) read the file's `work records:` line as a configured home.
  - Evals: workspaces get a switched-on `.conditor.md` unless a case sets `vars.switched_on: false`; the new nightly case `entry-not-switched-on` checks that a one-off script is written without `intake` or a work record.
- A specified prototype in `prototype`, `sdlc` 3.3.0: a clickable, multi-screen prototype built from the journeys and the design documents, for review and hand-off. It runs inside `design` after `intake` has stated the route, as the method that builds a frontend's [prototype evidence](plugins/sdlc/skills/artifacts/references/types/prototype.md). It is not a route step.
  - **Inputs before markup.** Journeys or a PRD are required, and a gap goes back to `define` or `analyze`. Screen specifications and data shapes are `design`'s documents (the design specification and the API specification or data model), so missing ones go back to the design step rather than being drafted inside the prototype. A data canon and starting principles are drafted for review, and a missing visual direction gets three proposals.
  - **Order of work.** One owner builds the design system first, pages follow in parallel with owned files, each page is critiqued from screenshots over several rounds, and fresh reviewers rank findings. Every later change goes to the design system first, and feedback becomes numbered principles.
  - **Drift check.** [`scripts/drift_check.py`](plugins/sdlc/skills/prototype/scripts/drift_check.py) reports pages that bypass the design system: colours written in pages (hex, colour functions including `color-mix()`, named colours), page rules and style attributes that change how a design-system class looks, stylesheets linked from outside the design system's folder and inline records. A `drift-ok` comment inside a rule or on the line above it records an exception, and the docstring lists what the check cannot see.
  - **One contract.** The prototype type reference stays the only definition. Its standard is a first slice (the design system and the key journeys of the accepted scope), its default home `prototypes/<milestone>/` has a row in [artifact homes](plugins/sdlc/skills/artifacts/references/homes.md), and its feedback section records the principle each point became. The method writes that record as its completion evidence.
  - The two probe references become one short [probes](plugins/sdlc/skills/prototype/references/probes.md) reference, and the description covers both shapes. Expertise comes from the design step's search, and the method declares it in `## Composition` without naming skills.
  - `interface-design` in `frontend-development` 0.8.3 points to installed prototyping expertise for a prototype's change flow instead of restating it.
  - Evals: nightly cases `prototype-change-design-system-first`, a conversation on the new `specified-prototype` fixture that starts at `intake`, and `prototype-no-journeys-stops`, which stops at intake's epic route with nothing built. `sources_except` keeps the principles file and design-system conventions out of the sources check in these and the two design trial cases.
- An *At a glance* block at the top of every activity, in `sdlc` 3.2.0, `strategy` 0.5.3 and `visualization` 0.1.7: **First** (usually the expertise search with the activity's own subjects), **Produces**, **Stops at** and **Next**. [Transitions](plugins/sdlc/skills/system/references/transitions.md#at-a-glance-each-activitys-entry-and-exit) owns the shape; `python scripts/validate_plugins.py` checks that every activity opens with it and that **Next** names every activity that follows it on a work-type route. `fix`, `review`, `plan` and `release` gain an expertise search; `plan` names `deliver` as the way to build tickets; a spike's `design` ends the route. In a lifecycle trial, agents often did a step's work without loading its skill, skipped its expertise and built after `plan` or a spike; the block puts each step's start and end where the agent reads first.
- Route discipline in `sdlc` 3.2.0, from lifecycle trials on Claude Code (Haiku) and OpenCode:
  - **The work record is the work item.** The ECR for a feature or improvement, the incident record for an incident, and an issue for an epic, bug, chore, spike, hotfix or ticket (`work_record` in `work-types.json`). The route's first step opens it in its home, a repository folder such as `docs/issues/` when there is no tracker: `intake`, or `fix` for a hotfix and `run-incident-response` for an incident. The PRD, project plan and research report are linked from it by the activities that write them. The project-level `docs/engagement-state.md` is gone; an epic's focus lives in its issue.
  - **Its first lines are the state.** A route line (`Route: bug — intake ✓ → analyze (checked) → design (checked) → fix ▸ → test → review → release`), ending `→ intake` when results go back there, and a `Profile:` line: the components and their software types, the areas touched and the stack. Each step reads them first and updates them at its stop. Steps and depths are copied from the route: work that looks smaller than its type is reclassified, not lightened. [Transitions](plugins/sdlc/skills/system/references/work-record.md) owns the notation.
  - **Work types by ordered questions.** The [first yes wins](plugins/sdlc/skills/system/references/work-types.md#choose-the-work-type), only the epic question is about size, and `plan` types tickets the same way. `standard-change` becomes `chore` and `emergency-fix` becomes `hotfix`. A bug's record is its issue, with an ECR only when the repair edits a standing document. A hotfix runs `fix`, `test`, an expedited `review`, `release` and `run-postmortem`. Work items a spike or review hands back start at `intake`, even after a go-ahead.
  - **Stops as data.** Each route activity stops as `check` (the user accepts the shown output), `ask` (ask before moving on) or `continue` (the implement, test and review loop). A standing go-ahead does not accept a `check` stop the user has not seen. Each *At a glance* Next names its successors as skills to load, or as a command for an activity only the user starts; running the test suite is not the `test` step. Not asking does not merge steps: under `continue` the next step loads its own skill and runs from its own First item, search included, even in the same turn. A delegate that runs a whole step starts from that step's First item and returns the expertise line from its own search; the delegator's search does not stand in for it.
  - **Expertise belongs to the step.** Each step after `intake` searches the installed skills of every plugin with the profile and its own work, loads what fits, and fills its line under `## Expertise by step`, which the record's opener writes empty for each later step. The line starts from what the step's own search printed, so reusing an earlier step's search does not count. Only a light check skips the search; a full step searches however small the change. The stop shows that line. Documents end with `## Sources` (what each section rests on) instead of `## Sources and expertise`.
  - **A skill search script**, `skills/system/scripts/search-skills.sh` in `sdlc` (plain `sh`, `find` and `awk`), ranks every installed skill by the rarer words of a query across names, descriptions and metadata, including skills a client dropped from its list to save space. It skips activities and `system` skills, hides weak matches, and ends with the step's expertise line ready to fill. The session bootstrap gives each client its path.
  - The `technical-writing`, `testing-journey` and `typescript-conventions` descriptions name the documents, steps and changes they serve, so the search finds them; the maintainer reference says how expertise descriptions should match it.
  - **The incident record** follows the ISO/IEC 20000-1 and ITIL incident record: classification, key times for detection, mitigation and recovery, and the related hotfix, bugs and postmortem.
  - Eval checks for the work record: its home, a full route line, `→ intake` where the work returns, the `Profile:` line, a filled expertise line and a search for each step that wrote, with skill loads counted by every method (skill tool, file read or shell read). New cases cover a hotfix and a feature.
  - Scratch files stay in an ignored folder inside the worktree, not in a system temporary directory.
- A turn reminder in the session bootstrap: one line, from the same text file, asking the agent to load the current step's skill and start with its *At a glance* First item. Claude Code delivers it with a `UserPromptSubmit` hook, OpenCode and Pi with each request. The bootstrap also sends an active production incident to `run-incident-response` instead of `intake`.

- A session bootstrap in `sdlc`: a short [text](plugins/sdlc/hooks/session-bootstrap.md), kept with the hooks that deliver it, that each new session receives so the agent starts software work with `intake` and loads each later activity, even for a small request. A named activity still runs directly, and `CONDITOR_BOOTSTRAP=off` turns it off for those who drive activities by hand. One text, delivered unchanged by a thin adapter per client: a `SessionStart` hook for Claude Code, a `sessionStart` hook and a generated `.cursor-plugin/plugin.json` for Cursor, a plugin for OpenCode (linked into its plugins folder) and an extension for Pi. See [session bootstrap](docs/installation.md#session-bootstrap). In a trial, small requests that entered `intake` went from 0 of 9 to 9 of 9 on both Claude Code (Haiku) and OpenCode ([results](evals/README.md#recorded-evidence-and-limits)); the shape follows obra/superpowers.
- Expertise per section in `sdlc` 3.0.0. A phase's subjects are the sections of the documents its activity writes, for the software types of the components in scope. For each section the [expertise rule](plugins/sdlc/skills/system/references/composition.md#search-expertise-per-section) searches the installed skills by description, loads what applies, researches primary sources when nothing matches and never skips a section silently. Every document ends with a `## Sources` table, one row per section, which the quality bar now requires; the expertise each step loaded goes on its line in the work record. Activities point at the rule instead of seeking capability by description, and nothing is written into project instruction files.
- Validation evidence for each software type: four new artifact types in the new `evidence` set, written by `design`: a [prototype](plugins/sdlc/skills/artifacts/references/types/prototype.md) (frontend), a [contract probe](plugins/sdlc/skills/artifacts/references/types/contract-probe.md) (backend), an [evaluation set](plugins/sdlc/skills/artifacts/references/types/evaluation-set.md) (AI) and [usage examples](plugins/sdlc/skills/artifacts/references/types/usage-examples.md) (library or CLI). `design` produces and revises them with the user, `plan` does not call a milestone ready without them unless the user decides to skip and that is recorded, `test` checks the build against them and `deliver` briefs name the evidence each ticket must match.
- The artifact registry owns who writes each document (`written_by`), which software types need it (`applies_to`) and which sections a type requires (`type_sections`). `python scripts/artifact_registry.py --check` validates them, checks each contract's `Written by` row and each type section against the contract headings, and generates a documents-by-phase-and-software-type table in the catalog and the reference page and the required-sections table in software types.
- Stopping points that ask the user to check the work: after `define`, `analyze` and `design` the stop shows the documents and evidence, puts each open decision as options with a recommendation and asks specific questions; a document becomes accepted only on the user's answer, and feedback is revised and shown again. `plan` shows milestones, tickets, dependencies, parallel steps, tiers, checks and a rough cost and duration and asks whether this is the right way to execute it. `release` asks one explicit question naming action, artifact and target.
- `review` adds a pass for each software type the change touches, such as user experience for a frontend.
- A workspace rule for all agents: everything a task creates stays inside the project workspace, in ignored folders.

- `deliver` workflow in `sdlc` 2.6.0: builds a set of ready tickets, usually a milestone. It takes the frontier of tickets whose dependencies have merged, runs each ticket's own route in a separate context and worktree, in parallel only where write paths and shared state allow, records status, results and rulings in the tracker, the PR, the project plan and the engagement state, and stops after one integrated review on the strongest available model to ask before `release`. It shows the first batch and asks before starting, settles small ambiguities as recorded rulings, and returns design decisions as decision requests while it continues with other tickets. It writes no code itself; `implement` stays the executor for one ticket. Dispatch gains capability tiers (`deep`, `standard`, `light`) chosen by the likely total cost to finish, including retries and review rounds, and parallel work in worktrees. The work order gains optional `capability`, `check` (`ci` or `ci+grader`), `verify` and `interfaces`. `plan` breakdowns weigh elapsed time, tokens, conflicts and coordination cost, add a step-by-lane table, interfaces per ticket, evidence enablers first and a tier and check per ticket, and hand off to `deliver`. New nightly eval case `deliver-first-batch`.
- The epic's ticket route in the work-type data (`returns_to.ticket_route`): `deliver` runs each planned ticket with `intake`, `analyze` and `design` as light checks that the SRS IDs and design sections it cites still hold, then `implement` and `test`. A real gap comes back as a decision request rather than a redesign inside the ticket. `analyze` and `design` name the planned ticket in their light-check mode, and scenario diagrams draw light checks as hollow stops, as the work-type cycle does.
- Generated `deliver-milestone` diagram on the concepts and usage pages: a milestone's tickets on the phase lanes, in the same style as the scenarios. The new-application and large-feature scenarios draw `deliver` running each ticket and one review of the whole milestone before release; the work-type cycle and lifecycle ring describe the epic as "plan cuts tickets and deliver runs them", and the factory diagram notes that the factory software takes the place of `deliver`.
- Work types in `sdlc` 2.4.0: `intake` is the single front door and classifies every request as an epic, feature, improvement, bug, standard change, spike, emergency fix or incident, with a mode (build or change a baseline) and a risk tier, and returns the route: which activities run fully, which only check and record the result, and which are skipped, and which records each creates or updates. `work-types.json` in `system` holds the types, routes and the signals that start maintenance work; `python scripts/work_types.py --check` validates it against skill metadata, the artifact registry and the work order, and generates the tables in the work-types reference, the artifact catalog's records by work type and the concepts page's signals table. The work order gains a `type` field and the intake outcome a `work_type`, `mode` and `route`.
- `define` activity in `sdlc`: owns the product decision and writes the PRD, in build or change mode, with feasibility, the first slice and milestone order, and stops at an accepted PRD. `strategy` 0.5.1 hands accepted bets to intake as epics, one per bet, routed to product definition.
- Build, change and light-check modes in `analyze` and `design`: change mode edits the SRS and SDD in place in the same pull request as the code and lists each edit in the ECR; a light check records "no requirement impact" or "no design impact". Maintenance activities name the signals they process and the work types they raise.
- Generated work-type cycle and four scenario diagrams (new application, bug from a customer, incident, security advisory) on the concepts and SDLC coverage pages, drawn from the work-type data and checked against the routes.
- Two generated README diagrams: `conditor-contrast` compares an agent alone with the same agent and Conditor, and `lifecycle-ring` condenses the work-type cycle to four example work types, each phase's main document, the stops where the agent asks and the expertise band, drawn from the work-type data.
- Seven nightly route eval cases on a new `route-requests` fixture, and trigger prompts for `define` and a support report at `intake`.
- Verified implementation loop in `sdlc` 2.3.0: `implement` writes tests with the code, starts the application locally with the project's documented commands and goes straight into `test` without asking; test findings return to implementation in the review-finding shape, with bounded repair rounds and a decision request when stuck; review then runs on the verified change and the user is asked once, with what changed and how it was tested. New references: verify before asking (`implement`), and test design, writing and running tests, exploratory UI verification and test findings (`test`). The ECR acceptance section and the test plan record planned verification before implementation. New nightly eval cases `implement-runs-and-tests` and `test-finding-returns-to-implement`.
- Strategy cycle phases in `strategy` 0.5.0: `understand`, `choose`, `commit` and `review` are `phase` values valid only in the `strategy` plugin, which no longer uses SDLC phases. `business-strategy` describes the cycle, review evidence reopening understand or choose, and the commit handoff of accepted roadmap bets to product definition. A generated strategy cycle diagram is on the concepts page. The validator rejects a strategy phase outside the plugin and an SDLC phase inside it.
- Ask before moving on: when an activity finishes, it shows what it wrote and where, then asks whether to continue to the named next activity or change something, instead of continuing or only suggesting. `system` transitions own the rule for `sdlc` 2.2.0, with the implement, test and review loop asking once the change is verified; each `sdlc` activity's close points at it, and each strategy activity closes with the same question from `business-strategy`.
- Generated documentation diagrams: `python scripts/diagrams/build.py` writes twelve theme-aware SVGs to `docs/images/` from skill metadata, the artifact registry and the SDLC roles table, and `--check` fails in CI when a committed diagram is stale. The README, SDLC coverage, engineering artifacts, concepts, factory and maintainer pages use them in place of the Mermaid and hand-drawn diagrams and the exploratory set.
- Parallel planning in `sdlc` 2.1.0: `plan` breakdowns predict each ticket's touched paths and end with a parallel plan (critical path, first ready batch, enabling contract tickets first, hotspot owners, when sequential work is cheaper), with detail in the new parallel breakdown reference. The project plan's ticket table gains a Touches column and hotspot owners. The work order gains an optional `depends_on`, and `write_paths` starts from the plan's prediction. `intake` checks collisions with in-flight work and sequences overlapping requests as `deferred` with `waiting-on-dependency`. Parallel increments regenerate generated files on the integration branch and fold standing-document edits in one change at a time. New nightly eval case `greenfield-parallel-tickets`.
- `nested-plugin-manifests` build adaptation: the built Humanizer skill leaves out the upstream repository's own `.claude-plugin/` directory, so claude.ai no longer skips the `documentation` plugin ("found nested: 'skills/humanizer/.claude-plugin/plugin.json'"). The built-output check rejects nested `.claude-plugin` directories. `documentation` 0.6.3.
- Built bundles carry `.claude-plugin/plugin.json`, derived from the root `plugin.json` with only the fields Claude defines, so claude.ai can validate the plugins from the repository marketplace. Other clients keep reading the root manifest.
- Claude Code marketplace catalog at the repository root, so `claude plugin marketplace add joao-aires/agent-skills-public` works without naming the distribution branch. Entries install the built bundles from `claude-marketplace`; `scripts/build_plugin_marketplaces.py --repository .` generates it and CI checks that it is current.
- Worked examples for an idea becoming an ECR, an accepted design becoming implementation evidence, and an incident becoming a postmortem.
- Evidence page covering what the eval suite measures, what it does not, how to run it and where its limits are recorded.
- Grader self-test that feeds known passing and failing expectations through the eval contract assertion without a model.
- Local install helper that builds selected bundles and prints a client fragment without editing user configuration.
- Review finding contract, deferral ledger and minimal-change decision ladder as references in their owning skills.
- Contribution, security, issue and pull request guidance, and a per-bundle release process.
- Dispatch protocol for delegated work: one implementing delegate per thread per phase, per-task and integrated review, a return envelope and host-limited degradation.
- Five standing document types in `artifacts`: software requirements specification (ISO/IEC/IEEE 29148), API specification (prose plus OpenAPI, AsyncAPI, GraphQL SDL or an MCP schema), security and privacy design with its threat analysis, test plan (ISO/IEC/IEEE 29119-3) and project plan. The repository README reference gains a README and CONTRIBUTING pair, the developer guide, that may be written before code exists.
- Greenfield foundation path in `system`: which activity writes which standing document for a new product, standing documents starting proposed and written per milestone, ECRs starting at the first buildable slice, and the entry criteria for the first milestone. It replaces the new-application flow of `develop`.
- `intake` activity in `sdlc`: classifies an incoming request or ticket, removes duplicates, checks product fit and the Definition of Ready, shapes the ticket's requirements, assigns a risk tier (R0 to R3) and ends at `ready`, `needs-clarification`, `escalate-to-product`, `deferred` or `rejected` with a reason code. Ticket text is treated as untrusted input.
- Factory ports in `system`: JSON Schemas for the work order, return record, evidence block, decision request, intake and stage outcomes and risk tiers (R0–R3), each with an example. `python scripts/ports.py --check` validates them and keeps the generated field tables current, and CI runs it. The delegation, dispatch, handoff, authority, transitions, engagement state and review findings references now link to the port fields instead of repeating them; the dispatch prompt gains activity, scope, risk tier, stopping point and untrusted-input lines, and its "Outcome" line is now "Objective".
- Run review reference in `system`: turning a flawed or blocked agent run into a context fix, a skill change or an eval case, and guidance for people managing agents on sampling output, limiting work in progress and owning the gates.
- Factory use page: what Conditor owns and what the host owns, the ports, the host requirements (queue and lease, isolated workspace, scoped credentials, independent reviewer, approval pinned to the commit, telemetry, untrusted input handling), one work order carried by different transports, and the evidence a person can check for what the methodology cannot enforce. The issue reference maps a ticket onto the work order.
- Eval runs take `--variant baseline|both` to run cases without Conditor skills and `--repeats N` (default 3); run records have a committed format and location under `evals/records/`.
- Multi-turn eval cases that run turn by turn in one session and score the skills loaded and the documents written at each turn, with tokens and cost recorded per turn and per stage.
- Eval cases for a greenfield drift from product talk to milestone readiness, standard documents instead of topic documents, an API listed only by endpoint, milestone tickets, hostile ticket text at intake and self-certified review.

### Changed

- **Plugins show as "Conditor …" in Claude Code**, for example *Conditor SDLC* and *Conditor Frontend: React*, so they are easy to find in `/plugin`. Each manifest has a `display_name`, which the build writes as Claude's `displayName`, and every plugin gets a patch version. Only the label changes: plugin names, commands such as `/sdlc:intake`, install commands and existing installs stay as they are. The Codex catalog is now labelled Conditor.
- **Shorter documentation with one owner per topic.** [Usage](docs/usage.md) keeps the new application, feature, bug and incident in full and lists the large feature, spike, security advisory and product insight in one table with their diagrams. [Concepts](docs/concepts.md) gains "Why does the process hold?", which lists each mechanism, what to inspect and what the trials measured, and turns the opt-in, work record and stops into short sections. The standards and signals tables move to the [reference](docs/reference.md), so `scripts/work_types.py` writes the signals table there. The README, installation and `sdlc` README link to the opt-in and expertise rules instead of restating them, the first step is `/letsgo` everywhere, [CONTRIBUTING](CONTRIBUTING.md) points to the maintainer guide for the full check list, and [docs](docs/README.md) opens with a reading order. The [evaluation suite](evals/README.md#recorded-evidence-and-limits) records the opt-in trial.
- **Descriptions use the words people type**, so clients and the skill search find them: E2E, Playwright and Cypress; Terraform, OpenTofu and Pulumi; SQL, slow query and EXPLAIN; LLM, RAG, evals and OTel; React Native and Expo; Tailwind and shadcn; Dockerfiles; READMEs and tutorials; Node.js and tsconfig. The CI/CD, repository tooling, infrastructure and SaaS descriptions say which part each one covers.
- **`ai-evaluation` owns cases, datasets and graders** in `ai-development` 0.16.0. `ai-testing` keeps the levels an AI feature is checked at and what each level proves, and links to it. The evaluation references move with the ownership.
- **The three `visualization` skills are started only by the user**, in 0.2.0: `disable-model-invocation: true` now enforces the `invocation: user` label they already had. Type the skill's name to start one.
- `business-strategy` in `strategy` 0.5.4 moves the six questions and the deep output shape into references read when needed, and drops from 533 to 308 lines.
- Skills outside `sdlc` no longer name its `intake` activity or assume its ECR; they refer to the delivery process and the project's design or change record. Eight stack plugin READMEs follow the README template. Local skills drop the unused `version` metadata, and two operations skills state that users can invoke them.
- **Consistency pass over the `sdlc` activities and references**, in `sdlc` 3.5.0.
  - **One shape for the activities.** The `run-*` activities and `setup` open with the same *At a glance* items as the route activities: name the focus, search expertise, show the list. Their **Next** items name skills to load. Every activity that lacked one has a `## Stopping point` heading. `deliver` and `retro` gain an *At a glance* block.
  - **Next steps match the route.** `setup` continues with the route's next step when `intake` put it on a route. `fix` suggests `/release` for a bug as well as a hotfix.
  - **`intake`** splits its two longest steps into lists, says that it runs in folders switched on with `/letsgo` or when asked, and links the [risk-tier port](plugins/sdlc/skills/system/references/ports/README.md#risk-assessment) for examples and required evidence.
  - **One owner per rule.** Overlapping references are merged; [migration](#sdlc-350) lists the files. `deliver` and the breakdown reference link [dispatch](plugins/sdlc/skills/system/references/dispatch.md) for tiers, isolation and merging. The table of what an activity defines moves to the [maintainer guide](docs/maintainer-reference.md#what-an-activity-defines).
  - **Contradictions fixed.** The `work records:` line of `.conditor.md` sets the home of issue records only, unless it names others. `intake` makes every light check. Shared coordination uses the work record the route names, not always an ECR. Sequence-view links open the sequence guide.

- The `system` references in `sdlc` 3.2.0 are reorganized so each concept lives in one file: the new [work record](plugins/sdlc/skills/system/references/work-record.md) and [proportion](plugins/sdlc/skills/system/references/proportion.md) references absorb six others, `plan` owns the [breakdown](plugins/sdlc/skills/plan/references/breakdown.md), the session bootstrap text sits with the hooks, and each port schema carries its examples. No rule changes; the [migration notes](#system-references-reorganized) map old files to new ones.
- Light checks no longer load their activity: the step before them makes the check at its own stop. For a bug, `intake` names the violated requirement and checks the design impact, and `fix` reproduces it; for an improvement, `intake` states the quality goal; inside `deliver`, a ticket's `intake` confirms that its cited requirement IDs and design sections still hold. Routes still show the light steps as hollow stops. A spike's `analyze` is now a full step, since it gathers the evidence.
- Every document contract's template ends with `## Sources`, and `python scripts/artifact_registry.py --check` fails a template without it.
- Evals: the agent's environment drops every `GIT_*` variable and ignores system and global git config; route checks come from the transcript and `work-types.json`; the simulated user's rules are scoped to the stop being judged; grading reads the full output and checks cited requirement IDs, ADR status and registry names; nightly runs default to a budget cap and an isolated `HOME`.
- `git-contributions` owns where worktrees go, including adding the folder to `.gitignore` or `.git/info/exclude` first; `dispatch` and `deliver` link to it. The expertise search skips skills marked for the user to start, and code-only work records its expertise list in the ECR or pull request.

- Findings from the third behavioural trial, in `sdlc` 3.1.0. `setup` writes no agent instruction file: commands, the artifact home map and the engagement-state location go in the README, `CONTRIBUTING.md` and the docs home map, and an existing `AGENTS.md` or `CLAUDE.md` stays as it is unless the user asks. The expertise rule is a visible step each activity runs before writing: it lists the sections and the stack in use, the skills the session lists for each or "none found", and loads them; "none installed" needs a read of the skill list, and an empty expertise line or a document without its `## Sources` table fails the activity's completion check. `intake` and `fix` descriptions match plain reports such as "a user says X happens", new work arriving mid-session (right after `setup`, for example) starts at `intake`, which states every route in one line, a standard change included, and no product code is written before the route, or for an epic before `define`'s stop. `fix` adds a regression test that fails first. A spike always ends, unasked, with a research report, an ADR (proposed or accepted) and work items. `deliver` names the model each tier runs on as the host reports it, keeps the turn open while workers run, creates worktrees inside the project in an ignored folder and updates every page that states status, the README included. When the question tool is missing or cancelled, activities ask in plain text and stop. Eval cases `setup-then-epic-same-session` and `route-plain-bug-report` (replacing `route-support-report-bug`), an unprompted `route-spike-adr`, and `models` and `worktrees` checks in the `deliver` group.
- Findings from the trial's frontend redesign step, also in `sdlc` 3.1.0. Once `intake` states a route, naming each step by its activity, the route is followed step by step: each step loads its activity, a standing document changes only in the activity that writes it, a skipped step is said and asked, and an expertise skill serves a step rather than replacing it; a request a specialist skill matches, such as "redesign the frontend", still starts at `intake`. `deliver`'s steps hold whoever builds a ticket: the first-batch question comes before code even after `plan`'s go-ahead, every ticket passes `test` and its light checks, the integrated review runs unasked before any merge question, and the run ends with an explicit release question. A delegate loads the activity its brief names first. Fixes for review findings are reviewed again before merge (`review`). `test` requires new or changed tests for new or changed behavior. A prototype covers the accepted scope, with anything else labelled as out-of-scope exploration. Where the host lets the agent set a model per delegate, `deliver` proposes one per tier, lighter for `light` work and stronger for `deep` builders and every reviewer, and says so when the host cannot. Sources tables include the skills delegates loaded, and a one-line note does not count. New nightly case `route-follows-stated-steps`; the `route` group gains `stated` and `owners`, the `deliver` group `integrated_review`, `rereview`, `tests` and `tier_models`, and `diff.with_tests` checks that changed code comes with tests.
- `deliver` in `sdlc` 3.0.0 asks before any code, and only for the go-ahead and the model use of the first batch; changes to the plan go back to `plan`. Tiers are `deep`, `standard` and `light` only and describe the work, not a model: every tier runs on the host's default subagent model unless the user mapped tiers to models. Inline building is a declared, recorded fallback for hosts without separate contexts, still with per-ticket branches, commits and light checks. Each ticket's PR description carries a line per light check. Status goes to the tracker or the default branch; only code waits on the integration branch. Deliver ends by telling the user to run `/release`.
- The ECR's default home is `docs/changes/` in the application repository, and an ECR is required whenever change mode edits a standing document. A project can still name an engineering workspace in its home map.
- A shared file is reserved only while its ticket is in progress; `intake` reads ticket status from the tracker rather than the plan's predicted paths, so a standard change is not blocked by finished tickets.
- Spikes always end with an ADR and the work items it implies.
- `setup` is model-invocable and keeps its stopping point; `intake` routes "set up this repo" to it. `project-conventions` never writes product code. When the next activity is user-only, the stop suggests the command.
- Skill descriptions are shortened to fit Claude Code's skill-listing budget of about 1% of the context window: listed characters fall from 16,076 to 6,502 for `sdlc` and from 54,602 to 33,871 for the whole collection. Upstream descriptions are unchanged. Patch versions for every bundle whose local descriptions changed: `ai-development`, `ai-python-development`, `backend-development`, `backend-python-development`, `browser-extension-development`, `database-development`, `database-postgresql-development`, `development-tooling`, `documentation`, `frontend-development`, `frontend-native-development`, `frontend-reactjs-development`, `go-development`, `operations-platforms`, `saas-development`, `strategy`, `typescript-development` and `visualization`.
- The conflict rule for parallel work in `sdlc` 2.6.0: shared state (migrations, contracts, lockfiles, generated files, standing documents) keeps one owner at a time and work that changes it runs in sequence; other overlaps in ordinary source files run in parallel, with ownership guiding where each change goes and the second to merge rebasing and fixing the conflict. `plan`, `intake`, delegation and dispatch follow.
- The README leads with what Conditor brings: a new headline, the contrast diagram, collapsed lifecycle and feature diagrams, three reasons to use it and what it brings to each role. The concepts page opens with the same pitch and the contrast diagram, and answers what Conditor brings and to whom. The overview diagram moves to the skills section of the reference.
- Quality and security reviews in `sdlc` 2.5.0: `improve` is renamed `run-quality-review` and `harden` is renamed `run-security-review`. Both are maintenance activities that assess the code and the running software (quality characteristics from ISO/IEC 25010) or code, configuration and data flows (security and privacy weaknesses), and stop at evidence-backed work items with a quality goal or threat, a suggested work type and a risk tier; neither changes code. The improvement route builds with `implement`, the signals table gains an internal security row, `fix` moves to the `implementation` phase, and the routes drop their phase overrides. Measuring before and after against the quality goal moves to the ECR and `test`, refactoring in behavior-preserving steps to `implement`, and fixing a known weakness at the component that owns the protection to `software-security`. New nightly eval case `quality-review-raises-work-items`. See [migration](#quality-and-security-reviews).
- Documentation is now the README plus three pages: a question-led concepts page with one-liners, a usage page that walks eight scenarios with a diagram, a step table and an example conversation each, and a reference page whose lookup tables `python scripts/reference.py --check` generates and CI checks. Four new scenario diagrams (large feature, feature, spike, product insight) join the existing four; the unused lifecycle loop and intake diagrams are removed. The SDLC coverage, skill reference, engineering artifacts, factory, evidence, metadata, upstream maintenance, stack support and release pages fold into these pages, the maintainer guide and the evaluation suite README; creative interface work moves into `frontend-development`. Plugin READMEs are cut to about 300 words, with patch version bumps. See [migration](#simplified-reader-path).
- `plan` loses its Decide mode, which moved to `define`, and serves only the epic route: rough milestones, then readiness and tickets milestone by milestone, in rolling waves. A single feature or bug never needs it. Postmortem and product feedback actions return to `intake` as work items. The starting-situations diagram is replaced by the scenario diagrams.
- Phase metadata in `sdlc` 2.2.0: `fix`, `improve` and `harden` are `maintenance` (corrective, perfective or adaptive, and preventive maintenance in ISO/IEC 14764) and still start during delivery when a defect or weakness turns up. `review` is `implementation`, the gate that closes it before merge. `run-dependency-maintenance`, `run-product-feedback-analysis` and `run-compliance-assessment` are `maintenance` too, so every `sdlc` activity has one SDLC phase; the validator rejects a `cross-phase` `sdlc` activity, while systems, methods and workflows keep `cross-phase`. The lifecycle diagram draws the three under Maintenance and `review` as the gate on the step from implementation to testing; the "Any phase" row is gone.
- The SDLC roles table adds a strategy row led by the founder or strategist, and the security engineer as a contributor to requirements, design and testing and a lead for hardening and security maintenance.
- `setup` records in a project's `AGENTS.md` where the engagement state file lives for project-level work, so a new session resumes from it.

- Root README and documentation map now present the collection as Conditor, the product-development methodology for coding agents. It was briefly named Staff; see [migration](#collection-name).
- Root README now leads with the outcome, audience, bundle groups, quickstart, evidence limits and documentation map.
- Installation guide adds a compatibility matrix, uninstall guidance and the local helper.
- The three new references are packaged in the `sdlc` bundle.
- The activity system skill is renamed `system`. It now also owns the phase handoff matrix, and its reading path lists the delegation, implementation preparation and review findings references. See [migration](#core-skills).
- The artifact system skill is renamed `artifacts`. See [migration](#core-skills).
- The artifact guide skills are folded into `artifacts`. Each artifact type now has one reference holding its contract, writing guide, readiness checks and example, with a field table naming the standard it follows, the question it answers, what it absorbs, its default home, its status and the activity that writes it. The architecture set is renamed the software design description and follows the arc42 chapters. The catalog's type table is generated from the registry, and `kind: guide` is retired. See [migration](#artifact-guides-become-type-references).
- The artifact catalog separates standing documents from change records, gives a one-page view of the standing set (generated from the type references), routes topics to the document that owns them and states that there are no topic documents. Software types now say which design description sections and standing documents each component type requires.
- Strategy: `craft-competitive-analysis` is now a reference of `run-market-scan`, and `craft-strategy-brief` a reference of `business-strategy`. See [migration](#strategy-consolidation).
- Strategy: `test-assumptions` merges into `validate-idea`, which now has a triage mode and an experiment mode.
- Strategy: `business-strategy` is the plugin's shared reasoning model. The agent no longer selects it on its own; the strategy activities read it and carry the routing. It reaches product and research expertise by capability through a `## Composition` section instead of naming `sdlc` skills.
- Strategy activity descriptions now say what each produces and name the conversational signals that mean it applies, without exclusion lists. Activities that rely on outside expertise state it in a `## Composition` section with the standard fallback.
- `refine` is renamed `analyze` and absorbs `write-spec`. Elicit mode covers uncertain needs, with interviews grounded in project documents and asynchronous questionnaires; synthesize mode turns an agreed conversation or decision into requirements. It writes the SRS when one exists or is warranted, otherwise the ECR requirements section. See [migration](#core-skills).
- Skill descriptions in every plugin follow one pattern per kind: an activity says what it produces and where it stops, a method names its discipline and what it decides, a workflow names its procedure and a system says it is a shared model. Activity and method descriptions name the conversational situations in which they apply. Exclusion lists and other plugins' skill names are removed. Upstream skills keep their own descriptions.
- `sdlc` and `documentation` skills that rely on another plugin's expertise declare it in a `## Composition` section: one line per connection type (stack, discipline, business and product, communication, operations platform, security and privacy) and the standard fallback. The old "when the affected stack has installed expertise" sentences become stack connections, and design, release, setup, test and the operations activities gain the other connections they rely on. Same-plugin links move to their point of use. Core skills no longer name stack skills or plugins: software types, the architecture scope and the catalog describe the expertise to look for instead. The `system` composition reference and `skill-authoring` describe the section.
- Stack plugins follow the same connection pattern: methods that rely on architecture, verification, release, observability, security or interface expertise from another plugin declare it in `## Composition` by type and capability, and no longer name `sdlc` skills or skills of other stack plugins.
- `validate_plugins.py` checks connections: a `## Composition` section uses only the six connection types in the fixed wording and ends with the fallback, a skill that relies on installed expertise has the section, and no local skill or reference names or links a skill or plugin from another plugin. The skill graph records each skill's connection types instead of composition edges from that section.
- `refine` is renamed `analyze` and absorbs `write-spec`. Elicit mode covers uncertain needs, with interviews grounded in project documents and asynchronous questionnaires; synthesize mode turns an agreed conversation or decision into requirements. It writes the SRS when one exists or is warranted, otherwise the ECR requirements section. See [migration](#local-skill-naming).
- `design` names its modes in the skill and records a design that a conversation already settled through its Decide mode.
- `grill-with-docs` and `to-questionnaire` are no longer acquired. `grill-me` is the interview skill; interviews grounded in project documents and asynchronous questionnaires are guidance in `analyze`'s elicit mode. See [migration](#core-skills).
- `review` is an authored activity in `sdlc` and replaces the acquired `code-review`. It keeps the standards and spec axes and the smell baseline, stops at findings, requires a context that did not write the change and sets its depth by the risk tier. The `code-review` acquisition and its tracker rewrite are removed. See [migration](#core-skills).
- `develop` is removed. The phase activities each keep one stopping point and suggest the next; a new product follows the greenfield foundation path in `system`. The local implementation flow moves to `implement` and the deferral ledger to `system`. See [migration](#core-skills).
- Methods use discipline names: `design-system` is renamed `software-architecture`, `design-security` is renamed `software-security`, and in `frontend-development` `design-research` is renamed `ux-research`. Their descriptions now name the situations in which they apply, and `software-security` and `ux-research` are no longer slash commands, matching the other methods. See [migration](#core-skills).
- `run-compliance-assessment` is now an activity with its own stopping point at the assurance assessment, including data protection impact assessments. It was a method composed by other activities.
- `plan` owns milestones: it defines them with entry and exit criteria in the project plan, answers whether a milestone is ready (ready, ready with limits or not ready, with what is missing, the loose ends and a recommendation) and breaks a milestone into slices and tickets in the work-order shape. New references cover backlog and prioritization, estimates and spikes, and status updates. `implement` keeps preparation inside one ticket.
- `release` gains a reference for drafting release notes from history.
- `implement` has one stopping point, a pushed change with green checks and settled review comments; its catalog row and body now agree. It prepares work inside one ticket, runs `review` before pushing and suggests the next activity.
- Activities that take over now name the focus, the document and section they write and the expertise they use, and suggest the next activity at a phase change. The phase handoff matrix gains intake, review and project planning rows.
- Documentation: [concepts](docs/concepts.md) owns the model that applies across the repository and replaces the architecture page, which is removed. The metadata page is now a reference of allowed values and validation rules. The documentation index is grouped by reader need: understand, use, run in a factory, extend and judge. See [migration](#repository-pages).
- `docs/` holds Markdown pages and `images/` only. The skills map pages become a generated skills table in the [reference](docs/reference.md#skills); the HTML skill graph and relationship board are removed with `scripts/skill_graph.py`, which nothing else read; the migration page moves into the [migration notes](#migration) below, with the retired skill names that `check_collection.py` flags in `scripts/retired-skill-names.txt`; and the restructure decision record is removed, its history kept in Git. See [migration](#simplified-reader-path).
- The `sdlc` README describes only the plugin's own activity, artifact, plane and home models and links concepts for the rest. Its artifact graph no longer uses a `coordinates` relation, which is not in the vocabulary.
- User guides, the root README and the artifact graph diagram use the current activity and artifact names, with intake, milestones in `plan`, `review` and the greenfield path; the root README gains a starting path from `intake` to `release`.
- The migration notes group every rename from the Conditor restructure in one section.
- Bundle versions are bumped for every bundle whose packaged content changed: a major version for `sdlc` and a minor version for `frontend-development`, because skills were renamed or removed; a minor version for `strategy`; patch versions for `ai-development`, `ai-python-development`, `backend-development`, `backend-python-development`, `development-tooling`, `documentation`, `operations-platforms`, `saas-development` and `visualization`, whose references and READMEs follow the new names.
- Eval harness: nightly builds every bundle its cases declare and skips cleanly without its secret; the trigger matrix installs one fixed inventory with distractor domains and scores loaded skills; weak cases now fail do-nothing and prompt-echo runs; the empty release gate is removed and the documented case counts are checked by lint.

### Fixed

- Stops, incident records and new-product foundations, in `sdlc` 3.6.1, from lifecycle trials on Claude Code (Haiku) and OpenCode:
  - **A cancelled question no longer counts as a yes.** The session bootstrap says that a step that asks waits for the user, and asks in the reply when the client's question tool is missing or cancelled. The rule was only in a reference that some runs never opened.
  - **`run-incident-response` opens the incident record first**, from what the report says, before it looks for the cause. A handoff or a question to the user also ends with the record up to date.
  - **On a new product's route, `setup` writes only documents**: the README and `CONTRIBUTING.md` with planned commands, and the artifact home map. `design` chooses the stack, and the application skeleton is the first enabling ticket that `plan` cuts.
  - Evals: new nightly cases `epic-setup-documents-only` and `incident-opens-record`.
- Session bootstrap and skill search, in `sdlc` 3.4.1:
  - Only a line that says exactly `process: off` switches a folder off; `process: office hours` no longer does.
  - Claude Code records which sessions have had the session text (an empty file per session id under `$TMPDIR`) instead of searching the transcript, so a session that merely read the bootstrap file still gets the text after `/letsgo`.
  - The OpenCode plugin gives the text it adds its own part id, and keeps a message sent as a plain string.
  - The skill search matches whole words and their plurals, and the start of a word from four letters: `ui` no longer finds "build". It also reads files with Windows line ends and quoted names.
- Evals: the OpenCode provider loads the session bootstrap plugin as an installation does, so its entry cases measure the installed behaviour; `CONDITOR_*` variables in the caller's shell no longer reach the agent; the new nightly case `letsgo-switches-on` covers the opt-in, and a `setup` prompt in the trigger matrix is now a near-miss for it.
- Repository checks: a build fails on files no source accounts for and on a stale Cursor manifest; the session bootstrap may name only current skills; work-type validation fails, rather than passing, when the work-order schema lists no types; upstream errors name their source.

### Migration

Renamed and removed skills ship without aliases. To upgrade an installation:

1. Preserve custom edits and identify the origin of existing copies or links.
2. [Build the desired plugins](docs/installation.md#select-additional-bundles) into a new destination. Built packages include local and pinned upstream skills, resources and notices; source directories omit acquisitions.
3. Replace complete affected packages through the client's supported route. Remove superseded copies to avoid duplicate names; do not overlay new files onto old directories.
4. Update saved prompts, project instructions, automations and private resource links using the tables below and the [current ownership catalogue](docs/maintainers/sources.md#plugin-ownership).
5. Confirm the selected skills are discoverable in the application workspace. Discovery establishes availability; correct agent behavior needs separate verification.

Building does not install or remove client plugins, configure tools or connect accounts. Preserve unrelated installations and settings. For current selection flags and client setup, use [Installation](docs/installation.md).

#### visualization 0.2.0

Start `architecture-diagramming`, `presentation-building` and `system-flow-explorer` by name, such as `/visualization:presentation-building` in Claude Code. A request like "make me a deck" no longer loads them where the client honors `disable-model-invocation`.

#### ai-development 0.16.0

`ai-testing/references/evaluation-program.md` moved to `ai-evaluation/references/`, and `ai-testing/references/evaluation-references.md` is split into `ai-testing/references/evidence-levels.md` and `ai-evaluation/references/cases-and-comparisons.md`.

#### sdlc 3.5.0

##### References merged

Update saved links to these files. The skills and their commands are unchanged.

| Removed | Now in |
| --- | --- |
| `run-postmortem/references/facilitation-guide.md` | `run-postmortem/references/facilitation.md` |
| `run-postmortem/references/followup-guide.md` | `run-postmortem/references/followup.md` |
| `software-architecture/references/cost-planning.md` | `software-architecture/references/cost.md` |
| `software-security/references/patterns-and-selection.md` | `software-security/references/identity-and-access.md` |
| `software-security/references/sources.md` | [Identity and access sources](docs/maintainers/sources.md#identity-and-access-sources) |
| `artifacts/references/storage/filesystem.md` | `artifacts/references/storage/coordination.md` |

#### sdlc 3.4.0

##### Switch projects on with `/letsgo`

The session bootstrap no longer sends software work to `intake` in every folder. In each project that should follow the process, type `/letsgo` once, or add a `.conditor.md` containing `process: on` at the repository root (or a parent folder for several repositories), and commit it. Automated runs that relied on the bootstrap can set `CONDITOR_BOOTSTRAP=on` instead.

#### sdlc 3.3.0

##### Prototype references merged

`sdlc` 3.3.0 renames no skill. The `prototype` references were reorganized; update private links and saved prompts that name the old paths:

| Old path | New home |
| --- | --- |
| `prototype/references/logic-probe.md` | [`prototype/references/probes.md`](plugins/sdlc/skills/prototype/references/probes.md#logic-probe-does-the-rule-hold-up), "Logic probe" |
| `prototype/references/ui-probe.md` | [`prototype/references/probes.md`](plugins/sdlc/skills/prototype/references/probes.md#layout-probe-which-structure-works-for-this-page), "Layout probe" |

A prototype that a project keeps under its own folder stays there; new ones default to `prototypes/<milestone>/`. A specified prototype's screen specifications and data shapes live in the design specification and the API specification or data model, not in the prototype folder.

#### sdlc 3.2.0

##### The work record replaces the engagement-state file

`sdlc` 3.2.0 renames no skill. A project that kept `docs/engagement-state.md`:

1. Move its focus, threads and decisions under the route line of the epic's issue (`docs/issues/` without a tracker), and delete the file.
2. Remove the engagement-state row from the docs home map. Without a tracker, add `docs/issues/` for issues; without an engineering workspace, add `docs/research/` for research reports.
3. Without a tracker, give each planned ticket an issue file in `docs/issues/` and link it from the project plan's ticket index; the issue file now carries the ticket's status.

##### System references reorganized

`sdlc` 3.2.0 moves the `system` references so that each concept has one file. Update private links and saved prompts that name the old paths:

| Old path | New home |
| --- | --- |
| `system/references/engagement-state.md` | [`system/references/work-record.md`](plugins/sdlc/skills/system/references/work-record.md) |
| `transitions.md`: the work record, parallel threads, re-entry and reopens, side topics | [`work-record.md`](plugins/sdlc/skills/system/references/work-record.md) |
| `transitions.md`: outcome graph and handoff evidence | [`handoff.md`](plugins/sdlc/skills/system/references/handoff.md#phase-handoff-matrix) |
| `handoff.md`: delegation envelope | [`delegation.md`](plugins/sdlc/skills/system/references/delegation.md#the-envelope) |
| `system/references/project-fit.md`, `minimal-change.md`, `deferral-ledger.md` and the proportionality sections | [`system/references/proportion.md`](plugins/sdlc/skills/system/references/proportion.md) |
| `system/references/run-review.md` | [`dispatch.md`](plugins/sdlc/skills/system/references/dispatch.md#when-a-run-goes-wrong), "When a run goes wrong" |
| `system/references/greenfield.md` | [`work-types.md`](plugins/sdlc/skills/system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline), "The greenfield path" |
| `system/references/implementation-preparation.md` and `plan/references/parallel-breakdown.md` | [`plan/references/breakdown.md`](plugins/sdlc/skills/plan/references/breakdown.md) |
| `system/references/session-bootstrap.md` | [`hooks/session-bootstrap.md`](plugins/sdlc/hooks/session-bootstrap.md) |
| `system/references/ports/examples/*.json` | The `examples` array of each port schema in [`system/references/ports/`](plugins/sdlc/skills/system/references/ports/README.md) |

##### Work types renamed: `chore` and `hotfix`

The `standard-change` work type is now `chore`, and `emergency-fix` is now `hotfix`. Their routes are unchanged. A project or factory that names work types:

1. Replace `standard-change` with `chore` and `emergency-fix` with `hotfix` in tracker labels, work orders sent to the work-order port, and any `Route:` lines still open.
2. Treat a pre-approved change list as risk tier R0 for those chores, since ITIL's standard and emergency changes are approval classes rather than work types.

#### sdlc 3.1.0

##### Trial findings: instruction files, expertise search, routing and deliver

`sdlc` 3.1.0 renames no skill. Rebuild and replace the `sdlc` package, then check these behaviors:

| Previous behavior | Current behavior |
| --- | --- |
| `setup` wrote a pointer to the artifact home map and the engagement state into `AGENTS.md` | `setup` writes no `AGENTS.md`, `CLAUDE.md` or other agent instruction file. The map lives in `docs/README.md` or `docs/artifact-homes.md`, linked from the README, and names the engagement-state file. An `AGENTS.md` an earlier setup wrote stays until you remove it; move anything you want to keep into the README or the docs home map. |
| The expertise rule was linked from each activity | Each activity shows its expertise search before writing and fails its completion check while its line under `## Expertise by step` in the work record is empty. Documents end with `## Sources`. Expect a short "Expertise search" list at the start of `analyze`, `design`, `implement`, `test` and `review`. |
| A request mid-session could go straight to the work | Every new piece of work starts at `intake`, which states its route in one line before any code. |
| A spike ended with an ADR, and a research report when needed | A spike always ends with a research report, an ADR and work items, without being asked. |
| `deliver` showed the default subagent model as the model of the session | `deliver` names the model as the host reports it and corrects the statement after the first workers return. Worktrees go in an ignored folder inside the project, such as `.worktrees/`; add it to `.gitignore`, or name another location in the request. |
| After intake, later steps could be skipped and their documents edited by hand | Each step on the stated route loads its activity, and the SRS, design documents and project plan change only in `analyze`, `design` and `plan`. A step is skipped only when the agent says so and you agree. |
| `deliver` left every tier on the default subagent model unless you mapped them | Where the host can set a model per delegate, the first-batch question proposes one per tier, with reviewers on the stronger model; answer it to accept or change the mapping. |
| `deliver` ended by pointing at `/release`, and fixes from a review could merge unreviewed | It runs the integrated review unasked, reviews fixes again before merge and ends with an explicit release question. Each ticket's commits carry tests for its behavior. |

#### sdlc 3.0.0

##### Expertise, evidence and stopping points

`sdlc` 3.0.0 renames no skill, so rebuild and replace the `sdlc` package and update saved prompts, project instructions and automations that relied on the old behavior:

| Previous behavior | Current behavior |
| --- | --- |
| Activities sought optional expertise "by capability" | The [expertise rule](plugins/sdlc/skills/system/references/composition.md#search-expertise-per-section) searches the installed skills for each section written and records them on the step's line in the work record; every document ends with `## Sources`. Add the table to documents you keep current. |
| Design validation only when uncertainty was material | A milestone needs the validation evidence for each component type it touches before `plan` calls it ready. To proceed without it, decide so explicitly; the decision is recorded as a readiness limit. |
| `define`, `analyze` and `design` asked only whether to continue | They show the documents and evidence, ask specific questions and accept a document only on your answer. Unattended runs leave documents `proposed`. |
| `deliver` named a model per tier (for example Opus, Sonnet, Haiku) | Tiers run on the host's default subagent model unless you map tiers to models; the first-batch question shows the mapping. Hosts that relied on the old mapping should state it in the first-batch answer or in project instructions. |
| `deliver` asked before `release` | Deliver ends by telling you to run `/release`. |
| ECR at `../engineering/changes/<name>/ecr.md` | `docs/changes/<NNNN>-<name>.md` in the application repository. To keep a separate engineering workspace, name it in the project's artifact home map. |
| `setup` was explicit-only | `setup` is model-invocable; the agent can start it for "set up this repo" and still stops at the foundation change. |
| The work-order `capability` description named model sizes | The tier names are unchanged; the descriptions describe the work only. |

#### sdlc 2.5.0

##### Quality and security reviews

`sdlc` 2.5.0 renames two activities and narrows them to one job: a maintenance activity notices problems and raises work, and a delivery activity carries it out. No aliases are shipped, so rebuild and replace the `sdlc` package and update saved prompts and links:

| Previous name | Current owner |
| --- | --- |
| `improve` | [`run-quality-review`](plugins/sdlc/skills/run-quality-review/SKILL.md) assesses the code and the running software and stops at work items with a quality goal. It no longer changes code: the work item goes to `intake` as an improvement, and `implement` builds it. |
| `harden` | [`run-security-review`](plugins/sdlc/skills/run-security-review/SKILL.md) assesses code, configuration and data flows and stops at work items with the threat. Remediation goes through `intake` and `implement`, with `software-security`. |
| `plugins/sdlc/skills/improve/references/architecture-scan.md` | `plugins/sdlc/skills/run-quality-review/references/architecture-scan.md` |
| `plugins/sdlc/skills/harden/references/security-diff-review.md` | `plugins/sdlc/skills/run-security-review/references/security-diff-review.md` |

A prompt such as "improve the export performance" or "harden this endpoint" that names the change and its goal now starts at `intake` as an improvement. `fix` is now in the `implementation` phase, as the build step of the bug and emergency-fix routes.

#### sdlc 2.4.0

##### Work types and the define activity

`sdlc` 2.4.0 adds the work type as a third core concept and a new activity, `define`. No skill is renamed or removed in 2.4.0, so rebuild and replace the `sdlc` package and update saved prompts that relied on the old behavior:

| Previous behavior | Current owner |
| --- | --- |
| `plan` in Decide mode: whether to pursue work, its first slice and feasibility | `define`, which writes the PRD and stops at an accepted one. `plan` keeps milestones, readiness and breakdown, planned in rolling waves. |
| "Use plan to start a new product" | Start at `intake` or `define`; the [greenfield foundation path](plugins/sdlc/skills/system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline) begins with `define`. |
| A single feature or bug routed through `plan` | `intake`, then the route for its work type; only epics use `plan`. |
| Work orders and intake results without a work type | An optional `type` on the [work order](plugins/sdlc/skills/system/references/ports/README.md#work-order), and `work_type`, `mode` and `route` on the intake result. Hosts that map tickets can carry the type as a Plane work item type, a GitHub issue type or a `type:` label. |

#### sdlc 2.0.0: Conditor restructure

The collection was renamed and its core skills reshaped. Rebuild and replace each complete package, then update saved prompts, project instructions and links with the tables below.

##### Collection name

The collection is named **Conditor**. It was briefly published as Staff, which pointed at staff engineering, while the collection covers business strategy, product management, delivery and operations. Plugin names, skill names and install commands are unchanged: the marketplace still carries the repository name, `agent-skills-public`. When the marketplace is renamed, the release that renames it will list the new install commands.

##### Core skills

| Previous name | Current name |
| --- | --- |
| `activity-system` | `system`, which also owns the phase handoff matrix |
| `artifact-system` | `artifacts` |
| `refine` | `analyze`, for requirements analysis; deciding whether a ticket is ready is the new `intake` activity |
| `write-spec` | `analyze` in synthesize mode; the synthesis checklist is a reference of `analyze` |
| `develop` | No single replacement. Move through the phase activities (`plan`, `analyze`, `design`, `implement`, `test`, `review`), each with its own stopping point. A new product follows the [greenfield foundation path](plugins/sdlc/skills/system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline). The local implementation flow is a reference of `implement`, and the deferral ledger a reference of `system`. |
| `code-review` (upstream) | `review`, an authored activity that stops at findings; `test` still owns verification evidence. The acquired `tdd` still says "see the `code-review` skill"; acquired files are not edited, so an agent finds `review` by its description |
| `grill-with-docs`, `to-questionnaire` | `grill-me` for an explicit interview; `analyze` elicit mode for interviews grounded in project documents and for asynchronous questionnaires |
| `design-system` | `software-architecture` |
| `design-security` | `software-security` |
| `design-research` (frontend-development) | `ux-research` |

`run-compliance-assessment` keeps its name and is now an activity with its own stopping point. `grilling` stays, hidden from the slash-command list, because `grill-me` routes to it.

##### Artifact guides become type references

The `guide-*` skills and the artifact contracts are merged into the `artifacts` skill. Each artifact type now has one reference that holds its contract, its writing guide, readiness checks and an example. Ask for the document by name, for example "write the ADR" or "draft the runbook"; the activity that writes it reads the reference. The architecture set is now the **software design description** (SDD), structured by the arc42 chapters, with the C4, sequence, state-machine and data-model views as its parts.

| Previous name | Current reference in `artifacts` |
| --- | --- |
| `guide-adr` | [Decision record](plugins/sdlc/skills/artifacts/references/types/adr.md) |
| `guide-architecture-views` | [C4 view](plugins/sdlc/skills/artifacts/references/types/c4-view.md) and [sequence view](plugins/sdlc/skills/artifacts/references/types/sequence-view.md) |
| `guide-assurance-assessment` | [Assurance assessment](plugins/sdlc/skills/artifacts/references/types/assurance-assessment.md) |
| `guide-compatibility-matrix` | [Compatibility matrix](plugins/sdlc/skills/artifacts/references/types/compatibility-matrix.md) |
| `guide-data-model` | [Data model](plugins/sdlc/skills/artifacts/references/types/data-model.md) |
| `guide-design-proposal` | [Design proposal](plugins/sdlc/skills/artifacts/references/types/design-proposal.md) |
| `guide-design-spec` | [UX/UI design specification](plugins/sdlc/skills/artifacts/references/types/design-spec.md) |
| `guide-ecr` | [ECR](plugins/sdlc/skills/artifacts/references/types/ecr.md) |
| `guide-incident-record` | [Incident record](plugins/sdlc/skills/artifacts/references/types/incident-record.md) |
| `guide-issue` | [Issue](plugins/sdlc/skills/artifacts/references/types/issue.md) |
| `guide-postmortem` | [Postmortem](plugins/sdlc/skills/artifacts/references/types/postmortem.md) |
| `guide-pr` | [Pull request](plugins/sdlc/skills/artifacts/references/types/pr.md) |
| `guide-prd` | [PRD](plugins/sdlc/skills/artifacts/references/types/prd.md) |
| `guide-product-feedback-analysis` | [Product feedback analysis](plugins/sdlc/skills/artifacts/references/types/product-feedback-analysis.md) |
| `guide-readme` | [Repository README](plugins/sdlc/skills/artifacts/references/types/repository-readme.md), with the [open-source patterns](plugins/sdlc/skills/artifacts/references/types/repository-readme-open-source.md) companion |
| `guide-release-note` | [Release note](plugins/sdlc/skills/artifacts/references/types/release-note.md) |
| `guide-research-report` | [Research report](plugins/sdlc/skills/artifacts/references/types/research-report.md) |
| `guide-rfc` | [RFC](plugins/sdlc/skills/artifacts/references/types/rfc.md) |
| `guide-roadmap` | [Roadmap](plugins/sdlc/skills/artifacts/references/types/roadmap.md) |
| `guide-runbook` | [Runbook](plugins/sdlc/skills/artifacts/references/types/runbook.md), with the [procedures](plugins/sdlc/skills/artifacts/references/types/runbook-procedures.md) companion |
| `guide-state-machine` | [State machine](plugins/sdlc/skills/artifacts/references/types/state-machine.md) |
| `guide-system-documentation` | [Software design description](plugins/sdlc/skills/artifacts/references/types/sdd.md), with the [current-state mapping](plugins/sdlc/skills/artifacts/references/types/sdd-current-state-mapping.md) companion |
| `architecture-set` (artifact) | [Software design description](plugins/sdlc/skills/artifacts/references/types/sdd.md) |
| New-application flow of the former end-to-end activity | [Greenfield foundation path](plugins/sdlc/skills/system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline) in `system` |

`kind: guide` is retired from the metadata vocabulary. The generated guide registry is replaced by the type tables in the [artifact catalog](plugins/sdlc/skills/artifacts/references/catalog.md).

##### Strategy consolidation

The `strategy` plugin keeps its activities and folds its supporting skills into references. Update saved prompts and links; no alias is shipped, so rebuild and replace the complete package.

| Former | Use instead |
| --- | --- |
| `craft-competitive-analysis` | The [competitive analysis guide](plugins/strategy/skills/run-market-scan/references/competitive-analysis-guide.md), a reference of `run-market-scan` |
| `craft-strategy-brief` | The [strategy brief guide](plugins/strategy/skills/business-strategy/references/strategy-brief-guide.md), a reference of `business-strategy` |
| `test-assumptions` | [validate-idea](plugins/strategy/skills/validate-idea/SKILL.md) in experiment mode; triage mode keeps the former premise check |

##### Implementation preparation

`plan` breaks a milestone into slices and tickets in the work-order shape and records them in the project plan. Preparation inside one ticket stays with `implement`, through the [preparation method](plugins/sdlc/skills/plan/references/breakdown.md#prepare-implementation). Update saved prompts that asked `plan` to order the tasks inside a single change: ask `implement` for an implementation breakdown and say where it should stop.

##### Repository pages

| Previous page | Current page |
| --- | --- |
| `docs/architecture.md` | [Concepts](docs/concepts.md), which also took over the conceptual sections of the metadata page |
| `docs/metadata.md` (metadata contract) | [Metadata reference](docs/maintainer-reference.md#metadata): allowed values and validation rules only |

#### Before sdlc 2.0.0

##### Plugin package split

Choose replacements for the capabilities you use. Plugin-qualified invocations change with their owning package: for example, `/development-workflow:test` becomes `/sdlc:test` where supported. Most skill names remain the same; use [Local skill naming](#local-skill-naming) for renames.

| Previous bundle | Replacement choices |
| --- | --- |
| development-workflow | sdlc; backend-development, documentation and development-tooling for their respective capabilities |
| business-strategy | strategy |
| application-operations | sdlc; operations-platforms for JVM, Kubernetes and AKS expertise |
| web-frontend | frontend-development; frontend-reactjs-development or frontend-native-development for matching implementations |
| python-backend | backend-python-development |
| ai-development with combined methods and implementation | ai-development for generic methods; ai-python-development, ai-adk-development or ai-langchain-development for selected implementations |
| visual-communication | visualization |

The ai-development plugin keeps its package name but contains only generic methods. Replace its complete directory to remove stale technical skills. The default build contains sdlc alone; select additional capabilities explicitly.

##### Local skill naming

Update saved references to renamed local skills. Upstream names remain unchanged, and duplicate aliases are not shipped. These are guidance names, not instructions to rename application code or change test frameworks.

| Previous local name | Current name |
| --- | --- |
| `project-bootstrap`, `maintain-project-foundations` | `project-conventions` |
| `build-consistent-frontend` | `frontend-conventions` |
| `build-python-backend` | `backend-conventions` |
| `design-interactions`, `interaction-design` | `interface-design` |
| `interface-craft`, `interface-quality`, `visual-design` | `interface-design` |
| `write-scannable-documentation`, `write-project-documentation` | `technical-writing` |
| `document-software-architecture`, `architecture-documentation`, `system-mapping` | The software design description reference in `artifacts` for current-state architecture documentation and artifact creation; `software-architecture` for proposed architecture |
| `documentation-writing` | `technical-writing` |
| `engineering-workspace` | `artifacts` storage references (`coordination`, `filesystem`, `providers`) |
| `reliability-design` | `software-architecture` reliability reference |
| `delivery-pipelines` | `ci-cd-pipelines` for pipeline design; `release` for the authorized action |
| `plan-application-capacity`, `optimize-application-cost` | `analyze-capacity-cost` |
| `credential-lifecycle`, `vulnerability-management` | `run-security-maintenance` |
| `postmortem-facilitation`, `postmortem-followup` | `run-postmortem` |
| `compliance-design`, `gdpr-readiness`, `soc2-readiness` | `run-compliance-assessment` |
| `operational-housekeeping` | `run-operations-review` |
| `runbook-engineering` | The runbook reference in `artifacts` |
| `runbook-authoring` | The runbook reference in `artifacts` |
| `observability-operations` | `software-architecture` observability guidance |
| `protect-and-restore-data` | The runbook reference in `artifacts` plus `software-architecture` continuity design |
| `deliver-reliable-changes` | `test` (verification and completion evidence) |
| Upstream `implement` | Local `implement` activity; upstream source link in the plugin README, no copied body |
| `workflow-help` | `system` (help mode) |
| `engineering-artifacts` | `artifacts` |
| `documentation-conventions` | No direct replacement. Placement and home resolution move to `artifacts`; the project-specific artifact home map is established by `setup` and `project-conventions`. |
| `test-end-to-end` | `testing-journey` |
| `test-application-performance` | `performance-testing` |
| `test-application-resilience` | `testing-resilience` |
| `build-evaluated-ai` | `ai-development` |
| `build-delivery-pipelines` | `ci-cd-pipelines` for pipeline design; `release` for the authorized action |
| `design-secure-features` | `software-security` |
| `contribute-code` | `git-contributions` |
| `architecture-diagraming` | `architecture-diagramming` |
| Standalone `backup-recovery` | The runbook reference in `artifacts` plus `software-architecture` continuity design |
| Standalone `cicd-release-management` | `ci-cd-pipelines` for pipeline design; `release` for the authorized action |

The documentation plugin now carries cross-type technical writing and prose editing only. Architecture documentation lives in the software design description reference in `artifacts`, for current-state explanation, artifact creation and review; `software-architecture` keeps proposed architecture.

The separately acquired Anthropic `frontend-design` entry point is also retired from frontend-development. It is replaced by `interface-design` for applicable design work, with [visual craft](plugins/frontend-development/skills/interface-design/references/visual-craft.md) loaded conditionally when an open creative direction warrants it. This is a migration of the packaged capability, not a rename of the upstream project's original skill.

##### AI implementation names and resource paths

The generic ai-development package contains ai-development, ai-testing and ai-operations. For the specific implementations, use ai-deepeval-testing and python-ai-observability in ai-python-development. Requests for the generic names select the disciplines rather than a Python SDK integration.

| Previous package/path | Current package/path |
| --- | --- |
| `ai-python-development/skills/ai-testing` | `ai-python-development/skills/ai-deepeval-testing` |
| `ai-python-development/skills/ai-operations` | `ai-python-development/skills/python-ai-observability` |
| `ai-development/skills/build-evaluated-ai/references/evaluation-references.md` or `ai-development/skills/ai-development/references/evaluation-references.md` | `ai-development/skills/ai-testing/references/evaluation-references.md` |

For other moved resources, locate the owning skill in the [catalogue](docs/maintainers/sources.md#plugin-ownership) and update private links to its current package. Selected quality-tool, local-environment, workflow/registry, telemetry-backend and browser-driver references belong to development-tooling; generic methods no longer contain those implementation instructions.

##### Legacy links

The legacy helper supports local symlink installations from this checkout:

```bash
./scripts/sync_skills.py status
./scripts/sync_skills.py sync
```

It repairs managed unchanged-name links, including broken links to old `skills/` or package paths, while preserving unrelated entries. It adds local skills only, requires the checkout to remain in place and does not migrate renamed basenames, copied directories or other checkouts. Inspect and clean up those entries manually. New installations should use complete built plugins.

##### Security ownership

Security and privacy design belongs to `sdlc`'s [software-security](plugins/sdlc/skills/software-security/SKILL.md); recurring security work belongs to [run-security-maintenance](plugins/sdlc/skills/run-security-maintenance/SKILL.md). Retain optional identity/access and specialist depth by capability. Replace the previous installation rather than overlaying files so a former security skill is removed; otherwise two copies may be discovered. No identity provider, account or live credential configuration is migrated.

##### Committed upstream snapshots

Upstream skills are committed inside their owning plugin folders. The build command stays the same and uses those snapshots without fetching repositories; its old `--cache` option is removed. Snapshot acquisition and updates now use Agent Depot, with explicit artifact commits and destinations in `agent-depot.json` and file identities in `agent-depot.lock.json`. These replace `upstream.lock.json`. See [upstream maintenance](docs/maintainer-reference.md#upstream-snapshots) before changing a managed folder.

Continue loading complete built bundles, since raw acquired skills do not yet contain the collection’s adaptations or generated notices. The legacy skills-only helper continues to expose authored skills only. Rebuild bundles when updating; avoid overlaying them onto edited client installations.

##### Upstream SDLC review

The acquired SDLC set was reviewed against the local activity, artifact and method model.

| Former | Use instead |
| --- | --- |
| `agents-md` | [Project conventions](plugins/sdlc/skills/project-conventions/references/repository-instructions.md) |
| `implement-spec` | [implement](plugins/sdlc/skills/implement/SKILL.md) with optional parallel increments in [implementation preparation](plugins/sdlc/skills/plan/references/breakdown.md#prepare-implementation) |
| `improve-codebase-architecture` | [run-quality-review](plugins/sdlc/skills/run-quality-review/SKILL.md) with optional [architecture scan](plugins/sdlc/skills/run-quality-review/references/architecture-scan.md) |
| `to-spec` | [analyze](plugins/sdlc/skills/analyze/SKILL.md) in synthesize mode |
| `property-based-testing` | [Property-based testing reference](plugins/sdlc/skills/test/references/property-based.md) |
| `differential-review` | [Security diff review reference](plugins/sdlc/skills/run-security-review/references/security-diff-review.md) |
| `research` | Local [research](plugins/sdlc/skills/research/SKILL.md) |
| `domain-modeling` | Local [domain modeling](plugins/sdlc/skills/domain-modeling/SKILL.md) |
| `prototype` | Local [prototype](plugins/sdlc/skills/prototype/SKILL.md) |
| `retro` | Local [retro](plugins/sdlc/skills/retro/SKILL.md) |
| `handoff` | Moved to [documentation](plugins/documentation/skills/handoff/SKILL.md) |
| `writing-for-agents` | Moved to [documentation](plugins/documentation/skills/writing-for-agents/SKILL.md); the documentation bundle now owns agent-instruction craft |

`writing-for-agents` keeps its upstream body, source pin, license and native controls. Its destination, packaging plugin and `pack: craft` labels now follow the documentation package; rebuild both `sdlc` and `documentation` so the old copy is removed and the new owner is discovered.

Structural renames:

| Former | Current |
| --- | --- |
| `system-design` | [software-architecture](plugins/sdlc/skills/software-architecture/SKILL.md) |
| `system-documentation` + `guide-architecture-set` | [Software design description reference](plugins/sdlc/skills/artifacts/references/types/sdd.md) |
| `guide-c4-view` + `guide-sequence-view` | [C4 view](plugins/sdlc/skills/artifacts/references/types/c4-view.md) and [sequence view](plugins/sdlc/skills/artifacts/references/types/sequence-view.md) references |
| `runbook` | [Runbook reference](plugins/sdlc/skills/artifacts/references/types/runbook.md) |
| `security-and-privacy-design` + `security-auth-development` | [software-security](plugins/sdlc/skills/software-security/SKILL.md) |
| `security-maintenance` | [run-security-maintenance](plugins/sdlc/skills/run-security-maintenance/SKILL.md) |
| `compliance-readiness` | [run-compliance-assessment](plugins/sdlc/skills/run-compliance-assessment/SKILL.md) |
| `capacity-and-cost` | [analyze-capacity-cost](plugins/sdlc/skills/analyze-capacity-cost/SKILL.md) |
| `operations-review` | [run-operations-review](plugins/sdlc/skills/run-operations-review/SKILL.md) |
| `incident-response` | [run-incident-response](plugins/sdlc/skills/run-incident-response/SKILL.md) |
| `production-readiness` | [run-production-readiness-review](plugins/sdlc/skills/run-production-readiness-review/SKILL.md) |
| `dependencies` | [run-dependency-maintenance](plugins/sdlc/skills/run-dependency-maintenance/SKILL.md) |
| `learn-from-product-feedback` | [run-product-feedback-analysis](plugins/sdlc/skills/run-product-feedback-analysis/SKILL.md) in `sdlc` |
| `product-management` | [product-direction](plugins/sdlc/skills/product-direction/SKILL.md) in `sdlc`; removed from `strategy` with no alias, so rebuild and reinstall |
| `business-opportunity-analysis` | Retired; use [business-strategy](plugins/strategy/skills/business-strategy/SKILL.md) |
| `postmortem` | [run-postmortem](plugins/sdlc/skills/run-postmortem/SKILL.md) |
| `resilience-testing` | [testing-resilience](plugins/sdlc/skills/testing-resilience/SKILL.md) |
| `journey-testing` | [testing-journey](plugins/frontend-development/skills/testing-journey/SKILL.md) in `frontend-development` |

`data-recovery` and `observability` are retired. Recovery design lives in `software-architecture/references/reliability-disaster-recovery.md`, recovery procedures in the runbook reference in `artifacts`, and readiness evidence in `run-production-readiness-review`. Observability design lives in `software-architecture/references/observability-and-monitoring.md`; incident response owns response and operations review owns recurring hygiene.

Rebuild bundles rather than overlaying an old installation.

##### Repository documentation paths

The repository's own guides moved from `documentation/` to `docs/`. Relative links inside the repository were updated in the same change. External bookmarks or copied links need the new paths:

| Previous path | Current path |
| --- | --- |
| `documentation/` | `docs/` |
| `documentation/start-here.md` | `docs/usage.md` |
| `documentation/railway-analogy.md` | Removed; `docs/concepts.md` explains composition and fallback |
| `documentation/maintainers/capability-expansion.md` | Removed; `docs/maintainers/sources.md` and the maintainer guide own current decisions |
| `documentation/maintainers/guidance-audit.md` | Removed; `skill-authoring` and the maintainer guide own the authoring rule |

#### Documentation pages

Repository pages only; no bundle version changes.

##### Simplified reader path

The documentation is now the README plus three pages: concepts, usage and reference. Bookmarks to the removed pages need the new paths:

| Previous page | Current page |
| --- | --- |
| `docs/sdlc.md` (SDLC coverage) | [Concepts](docs/concepts.md) for phases and work types, [usage](docs/usage.md) for the scenarios, [reference](docs/reference.md) for activities by phase and the roles table |
| `docs/sdlc-reference.md` (skills by area) | The [reference](docs/reference.md#skills); upstream techniques in the [source catalogue](docs/maintainers/sources.md) |
| `docs/skills-map.md` and `docs/skills-map.html` | [Reference: skills](docs/reference.md#skills); `python scripts/skill_map.py --inventory` prints the full classification |
| `docs/visualizations/` (skill graph and relationship board) | Removed; the [reference](docs/reference.md) and the [concepts](docs/concepts.md#how-do-skills-find-each-other) diagrams show how skills connect |
| `docs/migration.md` | These migration notes |
| `docs/decisions/0001-conditor-restructure.md` | Removed; the rationale is in [concepts](docs/concepts.md), the history in Git |
| `docs/artifact-workflow.md` | [Documents and homes](docs/reference.md#documents-and-homes) and the `artifacts` skill |
| `docs/factory.md` | [Concepts](docs/concepts.md#how-does-conditor-fit-a-software-factory) and the [reference](docs/reference.md#software-factory) |
| `docs/evidence.md` | [Evaluation suite](evals/README.md) |
| `docs/creative-interface.md` | `creative-interface.md` in the `frontend-development` plugin |
| `docs/metadata.md` | [Maintainer guide: metadata](docs/maintainer-reference.md#metadata) |
| `docs/maintainers/upstreams.md` | [Maintainer guide: upstream snapshots](docs/maintainer-reference.md#upstream-snapshots) |
| `docs/maintainers/adding-stack-support.md` | [Maintainer guide: add stack support](docs/maintainer-reference.md#add-stack-support) |
| `docs/maintainers/releases.md` | [Maintainer guide: releases](docs/maintainer-reference.md#releases) |

Plugin package names, skill names and project artifact paths are unaffected. A project's own `documentation/` folder remains a valid project convention; this change applies only to this repository.

## Versioning

There is no repository-wide version. Each bundle's `version` in `plugins/<name>/plugin.json` is authoritative for the instructions and resources in that bundle. A packaged change bumps that bundle's version and receives a tag and release note; repository-only changes such as CI, tests or reader documentation do not bump a bundle.

Do not repeat the current versions here. They are read from the manifests and change independently. Generated marketplace revisions are build output; they are not the version of record.

The repository is pre-1.0 for most bundles. A 0.x version communicates that the bundle's shape may still change; it does not promise compatibility between builds. Treat a built package, its notices and the source revision as the identity of what you installed.
