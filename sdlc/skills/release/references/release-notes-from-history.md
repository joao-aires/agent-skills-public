# Draft release notes from history

Use this reference when `release` drafts a [release note](../../artifacts/references/types/release-note.md) from the repository history: commits, merged pull requests, change records and the changelog. The release note reference owns the note's contract; this reference covers gathering and sorting the material.

## Fix the range

Identify the previous release (its tag or recorded revision) and the revision being released. The note covers exactly that range. When there is no previous tag, say what the note starts from.

```bash
git log --oneline <previous-tag>..<release-revision>
git log --merges --oneline <previous-tag>..<release-revision>
```

If the project uses a pull request host, list the pull requests merged into the release branch in the same range. Confirm the release revision is the one the release artifact was built from.

## Gather from the records, not only the commits

Commit subjects are a starting index, not the note. For each change in the range, read the pull request description and the linked ECR or issue: they say what changed for users, what migrates and what was verified. Prefer an existing `CHANGELOG.md` `Unreleased` section when the project keeps one; reconcile it with the range rather than writing a second list.

## Sort by what the reader must do

| Group | Include |
| --- | --- |
| Breaking changes and required actions | Removed or changed contracts, configuration, data migrations, minimum versions; each with the action the reader takes |
| New | Capabilities a user or operator can now use |
| Changed | Behavior that works differently, including defaults |
| Fixed | Defects a user could observe, described by symptom |
| Deprecated | What will be removed and when |
| Security | Fixed vulnerabilities, with identifiers where public |
| Known issues | Limits shipped knowingly, with workarounds |

Leave out internal refactoring, test and CI changes, and dependency bumps with no visible effect, unless an operator must act on them. Conventional Commit types (`feat`, `fix`, `refactor`, `chore`) help sort, but a `fix` can be breaking and a `feat` can be invisible; read the change.

## Check before publishing

- Every breaking change and required action from the range is listed, with what to do.
- Each entry describes the effect on the reader, not the code change.
- Verification states what was checked at the release revision and what was not.
- Links point at the pull requests, change records or advisories.
- Deferred shortcuts still open in the range are reconciled with the [deferral ledger](../../system/references/proportion.md#record-a-deliberate-shortcut).

Drafting a note does not publish it. Publishing follows the release's authority.
