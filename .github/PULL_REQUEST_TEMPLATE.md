## Summary

<!-- What changed, in one or two paragraphs. Link the accepted issue. -->

Closes #

## What changed

<!-- Group by reader or capability, not by file. -->

## Deliberately out of scope

<!-- Tags, GitHub metadata, model evals, unrelated cleanup or follow-ups that need separate authority. -->

## Verification

<!-- Paste the actual commands and outcomes. Keep failures and skipped checks visible. -->

| Check | Command | Result |
| --- | --- | --- |
| Manifests and metadata | `python scripts/validate_plugins.py` | |
| Links, names and inventories | `python scripts/check_collection.py` | |
| Artifact registry | `python scripts/artifact_registry.py --check` | |
| Factory ports | `python scripts/ports.py --check` | |
| Work types | `python scripts/work_types.py --check` | |
| Skill graph | `python scripts/skill_graph.py --check` | |
| Packaging tests | `python -m unittest discover -s tests` | |
| Eval lint | `npm --prefix evals run lint` | |
| Grader self-test | `npm --prefix evals test` | |
| Complete build | `python scripts/build_plugins.py --all --destination /tmp/built-agent-plugins` | |
| Built inventory | `python scripts/check_collection.py --built /tmp/built-agent-plugins` | |

Model evals were [ ] run / [ ] not run. If run, link the record and state the revision, model and limits. If not run, say why the change does not need one.

## Review notes

- [ ] Owning source changed; generated output was not edited.
- [ ] Acquired files, `agent-depot.json` and `agent-depot.lock.json` are untouched unless this is an accepted acquisition update.
- [ ] Every new relative link resolves and every changed diagram was inspected.
- [ ] Affected plugin versions were bumped and release notes are prepared when required.
- [ ] New claims are supported by a run, a recorded limit or an explicit "not checked".

Findings and review comments use the [four-part contract](../plugins/sdlc/skills/system/references/review-findings.md): what it does, what goes wrong, the smallest fix, and what happens if we skip it.
