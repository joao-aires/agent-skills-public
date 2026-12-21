# Repository instructions

## Source and ownership

- Edit owning sources under `plugins/<bundle>/`: `plugin.json`, `skills/<name>/SKILL.md`, neighboring resources and package-root framing. Build output is generated.
- Use the [ownership map](docs/maintainers/sources.md#plugin-ownership) to locate a capability. `agent-depot.json` owns accepted artifact commits, destinations and per-artifact `metadata.packaging`; `agent-depot.lock.json` owns snapshot identities. Managed upstream folders are immutable inputs; the builder applies adaptations only to generated bundles.
- Put new collection-specific methods and workflow expectations in authored companion skills or package framing. Do not patch acquired instructions to add them, including through new build-time rewrites. Existing declared output adaptations still require explicit review during upstream updates; their presence is not a reason to add another semantic patch.
- Keep packages self-contained. Preserve original strategy/visual resources, complete upstream groups, native invocation controls and licenses. Acquire public sources through Agent Depot at reviewed artifact commit pins and record adaptations in notices; never redistribute private installed skills.

For acquisition and updates, follow [upstream maintenance](docs/maintainer-reference.md#upstream-snapshots). Ordinary builds use committed resources and never fetch upstream repositories.

## Architecture and authoring

- Preserve independently useful generic activities, application disciplines, technical expertise and supporting capabilities. `sdlc` is the default build; technical packages are explicit additions and do not select an application stack.
- Select optional expertise by capability and actual available descriptions, without hardcoded cross-package names or a dependency resolver. Required same-package resources may use precise relative links. Without a specialist, retain acceptance standards using project evidence, general expertise and primary sources; distinguish missing guidance from missing tools or decisions.
- Write decision principles with applicability and completion evidence. Keep ordinary implementation choices with the project and agent; reserve strict sequences for real dependencies. Link conditional detail with a reading trigger, and keep each rule with its owner.
- Match the guidance to its job: workflows explain transitions, craft explains judgment, reference explains mechanisms and maintenance explains what to retain or change. Keep the reasoning intelligible, use structure according to meaning and follow the [authoring guidance](docs/maintainer-reference.md#keep-guidance-focused). No common template or expansion of every short skill is required.
- Generalize findings into decision guidance; put concrete reproductions in `evals/` or justified deterministic tests. Avoid incident-specific prohibition lists, generated applications, scaffolds and mandatory process machinery.
- Preserve explicit-only activity controls and the requested action scope. Descriptive metadata does not enforce permissions. Add MCP connections or client hooks only for a concrete need with documented setup.
- Use lowercase kebab-case: short activities for tasks and recognizable disciplines for support. Preserve upstream names and established operations terminology. Rename folders, frontmatter and maintained references together; record old names in the CHANGELOG migration notes and `scripts/retired-skill-names.txt` without duplicate aliases.

## Documentation and contributions

- Before adding a document, inspect existing indexes and authoritative pages; update the canonical owner where possible, otherwise add a focused document in the established location with navigable links. Use the artifact system's [artifact homes](plugins/sdlc/skills/artifacts/references/homes.md) and the repository artifact home map for placement.
- Update affected documentation alongside source changes and accepted decisions. Keep manifests, README, ownership/source catalogue and pins aligned; bump the owning version for packaged changes.
- Keep user guides organized by reader need and the maintainer entry short. Put source/evaluation detail in the existing maintainer references rather than a report per change. Add focused how-tos for recurring tasks. Keep implementation task/work-package status and PR chronology in the tracker or Git history; repository docs describe current behavior, source decisions, actionable migration and evidence limits.
- Use Humanizer when available for prose edits, preserving technical meaning, caveats, commands and links.
- Run the [prose review](plugins/documentation/skills/technical-writing/references/prose-review.md) on documentation, READMEs, skill bodies and artifact contracts before committing. It owns the sentence-level pass and links the Markdown file conventions.
 Verify client-specific examples against primary documentation and distinguish documented setup from exercised behavior.
- Follow [Git contributions](plugins/sdlc/skills/git-contributions/SKILL.md) for objective worktrees, Conventional Commits and structured PRs. Commit/push authority is separate from merge or deployment authority.

## Verification

Use the virtual environment and dependencies in [installation](docs/installation.md#build-the-bundles).

| Check | Command |
| --- | --- |
| Manifests, metadata, pins, containment and declared relationships | `python scripts/validate_plugins.py` |
| Maintained links and names | `python scripts/check_collection.py` |
| Eval config and case lint | `npm --prefix evals run lint` |
| Grader contract self-test | `npm --prefix evals test` |
| Deterministic eval gate (needs OpenCode and a model) | `npm --prefix evals run eval:ci` |
| Artifact/contract/guide registry | `python scripts/artifact_registry.py --check` |
| Factory port schemas, examples and field tables | `python scripts/ports.py --check` |
| Work types, routes and signals, and their generated tables | `python scripts/work_types.py --check` |
| Generated reference tables | `python scripts/reference.py --check` |
| Documentation diagram freshness | `python scripts/diagrams/build.py --check` |
| Root marketplace catalog freshness | `python scripts/build_plugin_marketplaces.py --repository . --check` |
| Skill classification inventory | `python scripts/skill_map.py --inventory` |
| Packaging and validation regressions | `python -m unittest discover -s tests -v` |

- Run relevant checks above; for packaging/resource changes also build into a new destination and check complete output. CI checks the default, full collection and each package independently. Add focused tests for changed packaging behavior; render/inspect changed diagrams and run affected resource checks.
- Package and definition checks establish structure, not agent adherence, application behavior or deployment. Run client installation, account setup and behavioral trials only within the request; record the actual revision, actions, results and limits.

## Detailed references

| Need | Source |
| --- | --- |
| Shared model: kinds, loading, connections, fallback and authority | [Concepts](docs/concepts.md) |
| Lookup tables: phases, routes, documents and homes, outcomes, roles, factory | [Reference](docs/reference.md) |
| Scenarios from request to release | [Usage](docs/usage.md) |
| Activity, artifact, plane and home models | [SDLC plugin README](plugins/sdlc/README.md), [artifact model](plugins/sdlc/skills/artifacts/references/model.md) |
| Software types and required design evidence | [Software types](plugins/sdlc/skills/artifacts/references/software-types.md) |
| Design options, proposal, validation and review | [Design activity](plugins/sdlc/skills/design/SKILL.md), [design proposal](plugins/sdlc/skills/artifacts/references/types/design-proposal.md) |
| Focus, parallel threads and reopens | [Engagement state](plugins/sdlc/skills/system/references/work-record.md#when-the-work-needs-an-engagement-state) |
| Allowed metadata values and validation rules | [Metadata reference](docs/maintainer-reference.md#metadata) |
| Contribution procedure, naming, build/check commands, upstream snapshots and releases | [Maintainer guide](docs/maintainer-reference.md) |
| Sources, licenses, adaptations and ownership | [Source catalogue](docs/maintainers/sources.md) |
| Eval suite, cases and recorded limits | [Evaluation suite](evals/README.md) |
| New framework, language or platform | [Adding stack support](docs/maintainer-reference.md#add-stack-support) |
| Replacing old packages or names | [Changelog migration notes](CHANGELOG.md#migration) |
