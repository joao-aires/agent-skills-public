# Contributing

Issues are welcome. Pull requests need prior discussion: open or comment on an issue before writing a large change so scope, ownership and acceptance are clear. This is a maintained personal collection rather than a community-governed project, and the maintainer decides what enters it.

There is no Code of Conduct file. Contribution is issue-first and pull requests arrive by prior discussion, so the repository does not present itself as a community with shared governance. Ordinary expectations still apply: keep discussion specific and technical, assume good faith and leave personal commentary out of issues, reviews and commits.

## What belongs here

- Fixes to repository-authored skills, references, tooling, docs and packaging.
- New guidance that fills a demonstrated gap in an existing activity or reference.
- Corrections to links, commands, client routes and recorded limits.
- Proposals for a new skill or bundle, discussed before implementation.
- Upstream updates that follow [upstream maintenance](docs/maintainer-reference.md#upstream-snapshots).

Acquired files are immutable inputs. Do not edit a skill imported under `plugins/<bundle>/skills/<name>/` when it is recorded in [agent-depot.json](agent-depot.json), and do not edit `agent-depot.json` or `agent-depot.lock.json` as part of a normal change. Change the owning authored skill, a local reference beside it, or the package framing instead. Upstream corrections belong in the upstream project or in a reviewed acquisition update.

Do not add or remove skills for a documentation or process gap. Prefer a reference beside the owning skill, a package README section or a repository guide. The collection's skill count is deliberate; changing it needs an accepted proposal, not a pull request that happens to add one.

## Before you start

1. Open or find an issue that states the problem, the affected bundle and the outcome you expect.
2. Wait for agreement on scope, or ask whether a pull request is wanted. A clear defect report can be handled directly when the maintainer asks for the fix.
3. Read [AGENTS.md](AGENTS.md), the [maintainer reference](docs/maintainer-reference.md) and the [ownership map](docs/maintainers/sources.md#plugin-ownership).
4. For a new capability, explain why an existing activity, reference or bundle cannot carry it.

## Local setup

Use the repository virtual environment and the validation dependencies from [installation](docs/installation.md#build-the-bundles):

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-validation.txt
npm ci --prefix evals --no-audit --no-fund
```

Edit owning sources under `plugins/<bundle>/`; build output is generated. Put durable artifacts in their established homes and update the pages that own the affected behavior.

## Checks

Run the checks that cover your change. The full set for a repository change:

| Check | Command |
| --- | --- |
| Manifests, metadata, pins, containment and declared relationships | `python scripts/validate_plugins.py` |
| Maintained links, names and package inventories | `python scripts/check_collection.py` |
| Artifact, contract and guide registry | `python scripts/artifact_registry.py --check` |
| Factory port schemas, examples and field tables | `python scripts/ports.py --check` |
| Skill graph freshness | `python scripts/skill_graph.py --check` |
| Skill classification inventory | `python scripts/skill_map.py --inventory` |
| Packaging and validation regressions | `python -m unittest discover -s tests` |
| Eval config and case lint | `npm --prefix evals run lint` |
| Grader self-test | `npm --prefix evals test` |
| Complete build and built-inventory check | `python scripts/build_plugins.py --all --destination /tmp/built-agent-plugins` then `python scripts/check_collection.py --built /tmp/built-agent-plugins` |

The destination must be new. Use a temporary path outside the checkout. Do not run model evals in a pull request; eval lint and the grader self-test are enough unless the maintainer asks for a recorded run. If a check cannot run, say which one and why in the pull request.

## Pull requests

- Use a worktree for the objective and a Conventional Commit message. See [git-contributions](plugins/sdlc/skills/git-contributions/SKILL.md).
- Keep one concern per pull request. Separate unrelated cleanup, dependency updates and skill proposals.
- Update affected documentation, links and version numbers. Bump the owning plugin version for a packaged change; see [release process](docs/maintainer-reference.md#releases).
- State what changed, what was deliberately left out and how each check behaved. The [pull request template](.github/PULL_REQUEST_TEMPLATE.md) asks for this.
- Link the accepted issue and any decision record or artifact that governs the change.
- Do not claim a client installation, benchmark or behavior that you did not actually run.

Reviews use a four-part finding contract: what the code or artifact does, what goes wrong, the smallest fix, and what happens if we skip it. A review also closes with what was not checked. See [review findings](plugins/sdlc/skills/system/references/review-findings.md).

## Proposals

A new skill, bundle or workflow starts as an issue using the skill proposal template. Include the outcome, trigger conditions, stopping point, evidence, nearest existing owner and the reason a reference or existing skill is insufficient. The maintainer decides whether it becomes work.

## Security

Do not report a vulnerability in a public issue. Follow [SECURITY.md](SECURITY.md).
