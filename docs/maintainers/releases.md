# Release process

This page is for maintainers. It covers bundle versions, tags, release notes and the follow-ups that cannot be completed in a pull request.

## Version model

Each bundle's `version` in `plugins/<name>/plugin.json` is authoritative. There is no repository-wide version, and the generated `claude-marketplace` branch is build output rather than a version of record.

- Bump the owning bundle when packaged content changes: skills, references, package README framing, notices or resources that ship in the build.
- A change outside every package, such as CI, evals, repository docs or the local install helper, does not bump a bundle.
- A change to a shared repository page does not license a version bump in an unrelated bundle.
- Do not add a second version field to a README, changelog or marketplace entry. The manifest is the source.

The [CHANGELOG](../../CHANGELOG.md) records unreleased repository work and explains why it does not repeat current versions. Release notes are written per bundle at tag time.

## Tag a bundle

Tag after the change is merged to `main`, validation is green and any required release note is written. The tag names the source revision; it does not publish the marketplace branch, which is produced by the workflow on a push to `main`.

Use the form `<bundle>-v<version>`:

```bash
git fetch origin
git switch main
git pull --ff-only
git tag -a sdlc-v1.12.4 -m "sdlc 1.12.4"
git push origin sdlc-v1.12.4
```

Before tagging:

- Confirm the version in `plugins/<bundle>/plugin.json` matches the tag.
- Confirm the PR's checks and the complete build passed at the merged revision.
- Confirm the generated marketplace branch contains the same bundle version, or record why the tag is source-only.
- Create follow-up issues for anything deferred by the release.

Do not move or delete a published tag. If a tag is wrong, publish a new patch version and note the correction in its release notes.

## Write the release note

Release notes are human-written and specific to the bundle. Do not auto-generate a commit list and call it a release note; readers need the user-visible outcome, the evidence and the limits.

```markdown
# sdlc 1.12.4

Released: 2026-12-02
Revision: <merged commit>

## Summary

One or two sentences on what this bundle now does better.

## Changes

- User-visible behavior, with the owning skill or reference.

## Fixes

- Defect and its observable correction.

## Migration

- Renamed skill, changed request, new build requirement, or "None".

## Verification

- Checks actually run at this revision and their results.
- Client installation or discovery steps performed, if any, and what remains unverified.

## Known limits

- Scenarios not exercised, clients not tested, or evidence that is still missing.
```

Write the note from the merged revision, not from the pull request description. If a check was skipped, say so. If a client install was not performed, do not imply it was.

Publish the note as a GitHub Release for the tag, using the tag name as the title. The release body is the note; the tag remains the identity.

## Follow-ups that cannot live in a pull request

A pull request can prepare text and changes, but these actions need maintainer permissions or repository settings and must be done separately:

- Set the repository description and topics in the About panel.
- Create and push annotated tags.
- Publish GitHub Releases and attach the human-written note.
- Verify the generated marketplace branch and its catalog entries after publication.
- Adjust branch protection, rulesets, Actions permissions or environment secrets.
- Enable or review private vulnerability reporting and other security settings.
- Announce the release elsewhere, if desired. No announcement is required.

Record the follow-ups in the release issue or checklist so they do not disappear when the pull request merges. Do not claim they are done because the code merged.

## Release checklist

- [ ] Owning bundle version bumped and manifest valid.
- [ ] Packaged resources and notices included; acquired files unchanged.
- [ ] `CHANGELOG.md` Unreleased entry written.
- [ ] Validation, links, registry, graph, tests, eval lint and grader self-test pass.
- [ ] Complete build and built-inventory check pass.
- [ ] Pull request merged to `main`; post-merge validation green.
- [ ] Tag created and pushed.
- [ ] Release note published.
- [ ] Generated marketplace branch checked for the same bundle version.
- [ ] Deferred work has an owner and a follow-up issue.
- [ ] Repository metadata and settings updated, or explicitly left unchanged.

## Related

- [Installation](../installation.md) covers client routes, updates and uninstall.
- [Evaluation suite](../../evals/README.md) covers behavioral checks and recorded limits.
- [Maintainer reference](../maintainer-reference.md) covers the change and validation workflow.
- [Source catalogue](sources.md) covers provenance and package ownership.
