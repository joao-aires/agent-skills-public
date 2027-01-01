# Maintainer guide

Use this page when changing, checking or releasing the collection. [Concepts](concepts.md) explains the model; the [source catalogue](maintainers/sources.md) records owners, upstream pins, licenses and adaptations; the [changelog migration notes](../CHANGELOG.md#migration) record renames.

<a id="upstream-catalogue"></a>
<a id="source-selection"></a>
<a id="matt-pocock-selection"></a>
<a id="generation-trials"></a>
<a id="recorded-evidence-and-limits"></a>

[Change the collection](#maintaining-the-collection) · [Metadata](#metadata) · [Naming](#naming-and-invocation) · [Keep guidance focused](#keep-guidance-focused) · [Add stack support](#add-stack-support) · [Upstream snapshots](#upstream-snapshots) · [Releases](#releases)

## Maintaining the collection

![Sources to edit, the offline build, generated output to leave alone, and the checks that confirm structure](images/repo-map.svg)

1. Edit the owning source under `plugins/<plugin>/`: `plugin.json`, `skills/<name>/SKILL.md` and its references, scripts and assets, and the plugin README ([template](maintainers/plugin-readme-template.md)). Build output is generated; never edit it.
2. For upstream skills, follow [upstream snapshots](#upstream-snapshots). Acquired folders are immutable inputs.
3. Update affected links, catalogue entries and the [changelog migration notes](../CHANGELOG.md#migration). Bump the plugin version when packaged content changes. Add focused tests for packaging behavior changes.
4. Run the checks, then build into a fresh destination and check the complete output.

The session bootstrap has one text, [`session-bootstrap.md`](../plugins/sdlc/hooks/session-bootstrap.md); the client adapters in `plugins/sdlc/hooks/`, `opencode/` and `pi/` only deliver it and fill in the search script's path. Edit the text, not the adapters, to change what the agent is told, and run `tests/test_session_bootstrap.py` and `tests/test_search_skills.py`.

```bash
python scripts/validate_plugins.py
python scripts/check_collection.py
npm --prefix evals run lint
npm --prefix evals test
python scripts/artifact_registry.py --check
python scripts/ports.py --check
python scripts/work_types.py --check
python scripts/reference.py --check
python scripts/build_plugin_marketplaces.py --repository . --check
python scripts/skill_map.py --inventory
python scripts/diagrams/build.py --check
python -m unittest discover -s tests -v
python scripts/build_plugins.py --all --destination <new-destination>
python scripts/check_collection.py --built <new-destination>
```

For a selected build, repeat the checker's `--plugin` arguments. The built-output check rejects missing or extra packages, resources that escape a package and missing framing. CI builds every plugin together and each one on its own. These checks establish structure, not agent behavior; that needs the [evaluation suite](../evals/README.md).

### Generated files

| File | Generator | Source |
| --- | --- | --- |
| `docs/images/*.svg` | `scripts/diagrams/build.py` | Skill metadata, the artifact registry, the work-type data, the package table in the source catalogue, the [roles table](reference.md#roles-across-the-phases) and the trial counts in `evals/records/process-outcomes.json`. Layout and labels live in `scripts/diagrams/figures.py` |
| Tables in `docs/reference.md`, including the skills table | `scripts/reference.py` | Skill metadata and `agent-depot.json` labels (through `scripts/skill_map.py`), the artifact registry, the port schemas and `work-types.json` |
| Route tables in the work-types reference, record tables in the artifact catalog and the signals table in `docs/reference.md` | `scripts/work_types.py --write` | `plugins/sdlc/skills/system/references/work-types.json` |
| Artifact catalog tables, the documents-by-phase table and the software-type section table | `scripts/artifact_registry.py --write` | `artifact-registry.json` (`written_by`, `applies_to`, `type_sections`), each type reference's field table and the writing skill's `metadata.phase`. The check fails when a reference's `Written by` row does not name a registry writer or a type section is not a contract heading |
| Port field tables | `scripts/ports.py` | The JSON Schemas in `system/references/ports/` |
| `.claude-plugin/marketplace.json` | `scripts/build_plugin_marketplaces.py --repository .` | Each manifest's name, display name, description and version |

The diagram build fails when a diagram names a missing or retired skill, draws one with the wrong kind, or sets text below 13px at GitHub's 880px width. After a change, run it with `--preview <dir>`, render the light and dark copies at 880px and look at them.

### Publication

The [publish workflow](../.github/workflows/publish-claude-marketplace.yml) runs the full validation at its revision, builds every plugin and publishes them from `main` to the `claude-marketplace` branch with Claude Code and Codex catalogs. A failed validation blocks it. The build writes each plugin's `.claude-plugin/plugin.json` from its root manifest, with only the fields Claude defines. Publications keep history, remove stale files and never force-push; never edit that branch by hand.

The root catalog's entries are `git-subdir` sources for the built plugins on `claude-marketplace`, never `plugins/<name>`, because source folders hold unadapted upstream snapshots. Regenerate it after adding a plugin or changing a manifest's name, description or version. A fork regenerates it with `--url` set to its repository. Between a merge and the next publication, the root catalog can list a version not yet published.

## Metadata

Metadata classifies skills for discovery, maintenance and generated inventories. It does not route work or grant permission. Every local skill declares these fields under `metadata` in its `SKILL.md` frontmatter:

| Field | Allowed values | Rule |
| --- | --- | --- |
| `kind` | `system`, `activity`, `method`, `workflow`, `reference` | Required. `reference` is allowed but unused: looked-up material belongs in a reference file |
| `domain` | `development`, `design`, `delivery`, `operations`, `security`, `governance`, `product`, `saas`, `frontend`, `backend`, `database`, `ai`, `tooling`, `platform`, `documentation`, `visualization`, `browser-extension`, `native`, `go`, `typescript` | Required |
| `phase` | SDLC: `planning`, `requirements`, `design`, `implementation`, `testing`, `deployment`, `maintenance`; strategy: `understand`, `choose`, `commit`, `review`; both: `cross-phase` | Required; one value. Strategy phases are valid only in `strategy`, which uses no SDLC phase. An `sdlc` activity always takes an SDLC phase; `cross-phase` is for systems, methods and workflows |
| `scope` | `generic`, `stack-specific` | Required. `stack-specific` also needs a non-empty `stack` |
| `invocation` | `user`, `agent`, `both` | Required. Who the skill mainly serves |
| `role` | `task`, `support` | Declared only by a `kind: system` skill |

The manifest's `display_name`, under `extensions`, is the label Claude Code shows in `/plugin`. It starts with `Conditor `, which `validate_plugins.py` checks. `name` stays the identifier in install commands, skill prefixes and settings, so changing it breaks existing installs.

Derived labels: `origin` is `local` or `upstream`; `pack` comes from the owning `plugin.json` (`sdlc`, `product` for `strategy`, `craft` for `documentation` and `visualization`, `technical` for the rest); `role` is `task` for an activity and `support` otherwise. A local skill may repeat a derived label only with the same value. Acquired skills get their labels from `agent-depot.json`; their files are not edited. `scripts/skill_schema.py` holds the allowed values.

Native controls are separate. `user-invocable: false` hides a slash command but keeps the skill available to the agent. `disable-model-invocation: true` stops the agent from choosing it. The validator rejects `invocation: user` with `user-invocable: false`, and an `agents/openai.yaml` that allows implicit invocation of a skill with `disable-model-invocation: true`.

<a id="router-skills"></a>
**Routers.** A router, such as `grill-me` pointing at `grilling`, is a user-invoked alias. It sets `disable-model-invocation: true`, stays user-invocable, points only at existing model-invoked skills, never at itself or another router, and carries no method of its own.

**Compositions.** Names and links under `## Composition` must resolve inside the same plugin. A capability in another plugin is described by its [connection type](concepts.md#connections).

**Software type is not skill metadata.** Do not add a `software_type` field to `SKILL.md` or to acquired labels. The type belongs to a component and is recorded in the change; [software types](../plugins/sdlc/skills/artifacts/references/software-types.md) own the four types. Artifact types are not skill metadata either; the [artifact catalog](../plugins/sdlc/skills/artifacts/references/catalog.md) lists them.

Moving a skill to another plugin changes its pack. Update local links, `agent-depot.json` and lock destinations for acquired skills, package counts, migration notes and the generated inventory with it.

## What an activity defines

Each activity skill answers these questions. The [activity catalog](../plugins/sdlc/skills/system/references/catalog.md) gives the short answers for each one, and its [At a glance block](../plugins/sdlc/skills/system/references/transitions.md#at-a-glance-each-activitys-entry-and-exit) states the entry, output, stop and next step.

| Field | Question |
| --- | --- |
| Identity | What activity is this? |
| Intent | What outcome does the requester want? |
| Entry conditions | What must be known or decided before it starts? |
| Output | What does the requester have afterward? |
| Stopping point | Where does this activity deliberately stop? |
| Authority | What may it read, write, publish, merge or deploy? |
| Artifacts | Which artifact types does it produce or consume? |
| Supporting methods | Which disciplines may deepen the work? |
| Evidence | What shows the activity is complete? |
| Transitions | What can follow, and what must not be silently invoked? |
| Invocation | User-facing, agent-support or explicit-only? |

## Naming and invocation

Use lowercase kebab-case: short activities for tasks (`analyze`, `test`, `review`) and recognizable disciplines for support (`interface-design`, `performance-testing`). Preserve upstream names and established operations terminology. Rename folders, frontmatter and maintained references together, and record the old name in the [changelog migration notes](../CHANGELOG.md#migration) and in `scripts/retired-skill-names.txt`, which `check_collection.py` uses to flag the old name in maintained documents and diagrams, without a duplicate alias. Some support skills set `user-invocable: false` to keep the command surface small; `product-direction`, `interface-design`, `backend-design`, `ux-writing` and `usability-research` stay directly selectable, with the same body for people and agents.

A skill that relies on another plugin's expertise ends with `## Composition`: one line per connection type it needs, naming the capability, plus the fallback sentence. `validate_plugins.py` rejects other type labels, a missing fallback and another plugin's skill names. It recognizes the established reliance phrasing ("installed … expertise, guidance or specialist", "affected stack"); reviewers still check new skills that phrase it differently.

**Description vocabulary.** An activity and the expertise it may consult must describe themselves in the same terms. Activities search with the work's profile, which is the kind of software, the area touched and the stack, plus the step's own work, as the [expertise search](../plugins/sdlc/skills/system/references/composition.md#search-expertise-per-section) describes. So an expertise description says what it covers in those words, and the work it helps with in plain verbs: designing, building, testing, reviewing, or writing a named kind of document. "Use when a change affects what a user does" under-triggers in a test step; "Use when testing or reviewing a change to what a user does" matches it. Use the canonical noun and the aliases users actually type: "PostgreSQL" with "Postgres, psql, Supabase"; "Kubernetes" with "K8s, Helm"; "Chrome Manifest V3" with "MV3, content script"; "Go" with "Golang, go.mod". The noun alone under-triggers. Do not use "Not for" to exclude work a method can inform; say "Informs X; Y owns the decision".

**Description budget.** Claude Code lists every model-invocable skill's name and description in a budget of about 1% of the context window, and drops descriptions, least-used first, when the listing overflows ([skills documentation](https://code.claude.com/docs/en/skills)). At roughly four characters per token that is about 8,000 characters for a 200k-token context and 40,000 for 1M. Keep a local description to one sentence of what the skill does and one of when to use it, about 150 to 220 characters, with the aliases users type. In 3.0.0 the `sdlc` listing is about 6,500 characters and the full collection about 34,000; 3.1.0 adds about 100 characters to `sdlc` for plain-report phrasing in `intake`, `fix` and `research`; upstream descriptions are kept as acquired.

## Keep guidance focused

Each rule has one owner, and others link to it: request scope and proportion in `system`, repository foundations in `project-conventions`, worktrees and pull requests in `git-contributions`, verification evidence in `test`, domain methods in the specialist skill. Run the [prose review](../plugins/documentation/skills/technical-writing/references/prose-review.md) before committing docs, READMEs, skills or contracts.

When revising a skill, start from the decision it helps make and the evidence that marks completion. State the desired behavior directly. Reserve strict sequences for real dependencies. There is no required template or target length. Judge each skill by five questions: can someone select it for the right work, perform the work, make a different choice when appropriate, find the detail they need, and judge the result?

| Knowledge | Where it belongs |
| --- | --- |
| Outcome, entry conditions, stopping point, authority, judgment, local standards | Skill body |
| Stable checklists, decision tables, worked examples | Local reference, linked with a reading trigger |
| Deterministic transformation or check | Script |
| Templates, fixtures, icons, fonts | Asset |
| API signatures, flags, versions, quotas, pricing | The external authority, linked or checked |
| Environment facts and inventories | The environment or a generated check |

Own the judgment and procedure, disclose branch detail, run the deterministic part, and link the authority. Keep detail inline only for safety or authority invariants, local conventions, non-obvious traps, or when the external source is unreliable or needed offline. An observed failure should improve a general rule, a pointer, a tool or an evaluation; keep the concrete reproduction in an eval case. A shorter skill is not, by itself, evidence of better behavior.

[skill-authoring](../plugins/documentation/skills/skill-authoring/SKILL.md) owns the authoring loop: define the outcome and the nearest neighbor, choose a skill, reference, script or no change, draft, test with and without the skill, revise and validate. [writing-for-agents](../plugins/documentation/skills/writing-for-agents/SKILL.md) owns agent-facing instruction craft. Before handing off, check that the skill can be selected without a near neighbor, that each behavior claim is tied to a command or scenario, that links resolve inside the built package, and that native controls and licenses are preserved. Do not claim independent testing when only the author reviewed it.

## Add stack support

Start from a real project need and the [reference](reference.md#more-lookups). A new stack usually needs focused technical conventions; product, design, implementation and verification keep their owners.

| Need | Change |
| --- | --- |
| A small variation within a stack | A conditional section or reference in the owning skill |
| Expertise useful across activities | A support skill with a precise description |
| A separately useful install choice | A new plugin |
| A new outcome with a different stopping point | Possibly an activity; a framework alone never needs one |

A stack skill lives at `plugins/<plugin>/skills/<name>/SKILL.md` with `scope: stack-specific`, a `stack` value and usually `user-invocable: false`. It explains the technology's decisions, failure boundaries and evidence, links substantial detail with reading triggers, and keeps links inside its plugin. It describes its capability so activities find it; no router registration or workflow edit is needed. Without it, activities still reason about transactions, recovery and verification.

A new plugin needs `plugins/<plugin>/plugin.json` (see the [schema](../schemas/plugin.schema.json)), its own version and license, a README, an entry in the source catalogue's package table and CI coverage in `.github/workflows/validate.yml`. Run the checks, a complete build and the independent build. Before claiming behavior, run scoped evals: a matching-stack change, an application on another stack that must stay intact, and a standalone install without optional methods.

## Upstream snapshots

Third-party skills are acquired with Agent Depot and committed unmodified under `plugins/<owner>/skills/<name>/`. Builds use them offline and apply declared adaptations only to the output.

| Record | Purpose |
| --- | --- |
| [agent-depot.json](../agent-depot.json) `sources` | Each upstream repository, declared once |
| `artifacts` in the same file | Each skill's accepted `commit`, root, destination and license mappings; optional `track` (such as `{ "branch": "main" }`) says where to look for candidates |
| `artifacts.<id>.metadata.packaging` | `plugin` (must match the destination), `license`, `license_path`, `adaptations` (allowlisted output transformations) and `labels` |
| [agent-depot.lock.json](../agent-depot.lock.json) | Accepted declarations, file hashes and executable modes |
| [tooling/agent-depot.json](../tooling/agent-depot.json) | The pinned maintenance CLI revision |

Never edit a managed folder or the lockfile to accept drift. Put collection-specific guidance in an authored companion skill or the plugin README, not in a new build-time rewrite. Existing adaptations are reviewed on every update because wording-dependent replacements can break.

The CLI needs Git and Node.js 22.12 or newer:

```bash
git clone https://github.com/joao-aires/agent-depot.git .agent-depot/tool
git -C .agent-depot/tool checkout --detach "$(node -p "require('./tooling/agent-depot.json').commit")"
npm --prefix .agent-depot/tool ci --ignore-scripts
npm --prefix .agent-depot/tool run build
node .agent-depot/tool/dist/cli.js --json verify
```

`.agent-depot/` is ignored local state; keep its transaction records until recovery is complete. To add or update a skill, review the upstream method, resources and license, declare or change the artifact with a full commit, then plan, inspect and apply:

```bash
node .agent-depot/tool/dist/cli.js plan --artifact <id> --to <full-commit> --output /tmp/<new-name>.json
node .agent-depot/tool/dist/cli.js diff /tmp/<new-name>.json --patch
node .agent-depot/tool/dist/cli.js update --plan /tmp/<new-name>.json
node .agent-depot/tool/dist/cli.js verify
```

Review the exact diff: removed resources, license changes, invocation controls and changed instructions. Add a `-text` rule in `.gitattributes` for a new destination, keep groups of mutually required skills together, bump the owning plugin version, run the checks and inspect the built output. Commit the declaration, lock, snapshots and consumer changes together, and revert them together. `sync` restores missing locked snapshots; `recover` finishes an interrupted operation. A metadata-only change leaves snapshots untouched; bump the version only if the built output changes.

CI verifies committed snapshots offline. The upstream-maintenance workflow runs from `main` on a schedule or manual dispatch, checks only artifacts with a `track` policy (or one named artifact and commit), and opens a review pull request with patch bumps. It never merges, and it does not judge whether new instructions are suitable.

## Releases

Each plugin's `version` in `plugins/<name>/plugin.json` is the only version. Bump it when packaged content changes: skills, references, the plugin README, notices or resources. Changes outside every package, such as CI, evals or repository docs, bump nothing.

Tag after the merge to `main` is green, as `<plugin>-v<version>`:

```bash
git switch main && git pull --ff-only
git tag -a sdlc-v2.4.0 -m "sdlc 2.4.0"
git push origin sdlc-v2.4.0
```

Before tagging, confirm the manifest version matches the tag and that the marketplace branch publishes it. Never move or delete a published tag; publish a new patch instead. Publish a human-written GitHub Release for the tag, from the merged revision, with these sections: Summary, Changes, Fixes, Migration, Verification (checks actually run, client steps performed and what remains unverified) and Known limits. Record unreleased work in the [CHANGELOG](../CHANGELOG.md).

Some follow-ups need repository permissions and cannot live in a pull request: tags and releases, the About panel, branch protection, Actions permissions and secrets, and security settings. Track them in a release issue, and do not call them done because the code merged.
