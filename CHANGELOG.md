# Changelog

Notable changes to the repository and its bundles. This file records unreleased work on `main`; a bundle's release notes belong to its tag. See [release process](docs/maintainers/releases.md).

## Unreleased

### Added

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

- Root README and documentation map now present the collection as Conditor, the product-development methodology for coding agents. It was briefly named Staff; see [migration](docs/migration.md#collection-name).
- Root README now leads with the outcome, audience, bundle groups, quickstart, evidence limits and documentation map.
- Installation guide adds a compatibility matrix, uninstall guidance and the local helper.
- The three new references are packaged in the `sdlc` bundle.
- The activity system skill is renamed `system`. It now also owns the phase handoff matrix, and its reading path lists the delegation, implementation preparation and review findings references. See [migration](docs/migration.md#core-skills).
- The artifact system skill is renamed `artifacts`. See [migration](docs/migration.md#core-skills).
- The artifact guide skills are folded into `artifacts`. Each artifact type now has one reference holding its contract, writing guide, readiness checks and example, with a field table naming the standard it follows, the question it answers, what it absorbs, its default home, its status and the activity that writes it. The architecture set is renamed the software design description and follows the arc42 chapters. The catalog's type table is generated from the registry, and `kind: guide` is retired. See [migration](docs/migration.md#artifact-guides-become-type-references).
- The artifact catalog separates standing documents from change records, gives a one-page view of the standing set (generated from the type references), routes topics to the document that owns them and states that there are no topic documents. Software types now say which design description sections and standing documents each component type requires.
- Strategy: `craft-competitive-analysis` is now a reference of `run-market-scan`, and `craft-strategy-brief` a reference of `business-strategy`. See [migration](docs/migration.md#strategy-consolidation).
- Strategy: `test-assumptions` merges into `validate-idea`, which now has a triage mode and an experiment mode.
- Strategy: `business-strategy` is the plugin's shared reasoning model. The agent no longer selects it on its own; the strategy activities read it and carry the routing. It reaches product and research expertise by capability through a `## Composition` section instead of naming `sdlc` skills.
- Strategy activity descriptions now say what each produces and name the conversational signals that mean it applies, without exclusion lists. Activities that rely on outside expertise state it in a `## Composition` section with the standard fallback.
- `refine` is renamed `analyze` and absorbs `write-spec`. Elicit mode covers uncertain needs, with interviews grounded in project documents and asynchronous questionnaires; synthesize mode turns an agreed conversation or decision into requirements. It writes the SRS when one exists or is warranted, otherwise the ECR requirements section. See [migration](docs/migration.md#core-skills).
- Skill descriptions in every plugin follow one pattern per kind: an activity says what it produces and where it stops, a method names its discipline and what it decides, a workflow names its procedure and a system says it is a shared model. Activity and method descriptions name the conversational situations in which they apply. Exclusion lists and other plugins' skill names are removed. Upstream skills keep their own descriptions.
- `refine` is renamed `analyze` and absorbs `write-spec`. Elicit mode covers uncertain needs, with interviews grounded in project documents and asynchronous questionnaires; synthesize mode turns an agreed conversation or decision into requirements. It writes the SRS when one exists or is warranted, otherwise the ECR requirements section. See [migration](docs/migration.md#local-skill-naming).
- `design` names its modes in the skill and records a design that a conversation already settled through its Decide mode.
- `grill-with-docs` and `to-questionnaire` are no longer acquired. `grill-me` is the interview skill; interviews grounded in project documents and asynchronous questionnaires are guidance in `analyze`'s elicit mode. See [migration](docs/migration.md#core-skills).
- `review` is an authored activity in `sdlc` and replaces the acquired `code-review`. It keeps the standards and spec axes and the smell baseline, stops at findings, requires a context that did not write the change and sets its depth by the risk tier. The `code-review` acquisition and its tracker rewrite are removed. See [migration](docs/migration.md#core-skills).
- `develop` is removed. The phase activities each keep one stopping point and suggest the next; a new product follows the greenfield foundation path in `system`. The local implementation flow moves to `implement` and the deferral ledger to `system`. See [migration](docs/migration.md#core-skills).
- Methods use discipline names: `design-system` is renamed `software-architecture`, `design-security` is renamed `software-security`, and in `frontend-development` `design-research` is renamed `ux-research`. Their descriptions now name the situations in which they apply, and `software-security` and `ux-research` are no longer slash commands, matching the other methods. See [migration](docs/migration.md#core-skills).
- `run-compliance-assessment` is now an activity with its own stopping point at the assurance assessment, including data protection impact assessments. It was a method composed by other activities.
- `plan` owns milestones: it defines them with entry and exit criteria in the project plan, answers whether a milestone is ready (ready, ready with limits or not ready, with what is missing, the loose ends and a recommendation) and breaks a milestone into slices and tickets in the work-order shape. New references cover backlog and prioritization, estimates and spikes, and status updates. `implement` keeps preparation inside one ticket.
- `release` gains a reference for drafting release notes from history.
- `implement` has one stopping point, a pushed change with green checks and settled review comments; its catalog row and body now agree. It prepares work inside one ticket, runs `review` before pushing and suggests the next activity.
- Activities that take over now name the focus, the document and section they write and the expertise they use, and suggest the next activity at a phase change. The phase handoff matrix gains intake, review and project planning rows.
- Documentation: [concepts](docs/concepts.md) owns the model that applies across the repository and replaces the architecture page, which is removed. The metadata page is now a reference of allowed values and validation rules. The documentation index is grouped by reader need: understand, use, run in a factory, extend and judge. See [migration](docs/migration.md#repository-pages).
- The `sdlc` README describes only the plugin's own activity, artifact, plane and home models and links concepts for the rest. Its artifact graph no longer uses a `coordinates` relation, which is not in the vocabulary.
- User guides, the root README and the artifact graph diagram use the current activity and artifact names, with intake, milestones in `plan`, `review` and the greenfield path; the root README gains a starting path from `intake` to `release`.
- The migration page groups every rename from the Conditor restructure in one section.
- Bundle versions are bumped for every bundle whose packaged content changed: a major version for `sdlc` and a minor version for `frontend-development`, because skills were renamed or removed; a minor version for `strategy`; patch versions for `ai-development`, `ai-python-development`, `backend-development`, `backend-python-development`, `development-tooling`, `documentation`, `operations-platforms`, `saas-development` and `visualization`, whose references and READMEs follow the new names.
- Eval harness: nightly builds every bundle its cases declare and skips cleanly without its secret; the trigger matrix installs one fixed inventory with distractor domains and scores loaded skills; weak cases now fail do-nothing and prompt-echo runs; the empty release gate is removed and the documented case counts are checked by lint.

## Versioning

There is no repository-wide version. Each bundle's `version` in `plugins/<name>/plugin.json` is authoritative for the instructions and resources in that bundle. A packaged change bumps that bundle's version and receives a tag and release note; repository-only changes such as CI, tests or reader documentation do not bump a bundle.

Do not repeat the current versions here. They are read from the manifests and change independently. Generated marketplace revisions are build output; they are not the version of record.

The repository is pre-1.0 for most bundles. A 0.x version communicates that the bundle's shape may still change; it does not promise compatibility between builds. Treat a built package, its notices and the source revision as the identity of what you installed.
