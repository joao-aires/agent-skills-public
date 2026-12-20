# Compatibility matrix: the bounded consumer claim

A **compatibility matrix** states which versions, platforms, runtimes and consumer combinations a public surface supports, and the evidence for each claim. It turns "it works" into a bounded claim for the consumer who must decide whether to depend on the surface. It is not the API contract, which the API specification owns, and it is not a consumer test; it records what the tests showed. Release notes and the API specification link it.

| Field | Value |
| --- | --- |
| Set | Supporting record (delivery) |
| Standard | None; this reference is the shape |
| Answers | Can I depend on this surface with my version, platform and runtime, and what evidence says so? |
| Absorbs | Support policy tables, platform and runtime ranges, deprecation and migration notes for the surface |
| Default home | Repository docs, release notes or the package's compatibility page |
| Status | `draft`, `published` or `superseded`. A published matrix still dates its claim. |
| Written by | `test` or `release`. Updated when the contract or supported range changes. |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A prospective consumer must be able to answer:

1. What public surface is in scope?
2. Which versions, platforms, runtimes and dependency ranges are supported?
3. Which combinations were actually tested, and where is the evidence?
4. Which combinations are unsupported, best-effort or known to fail?
5. What is deprecated, and what is the migration path?
6. How current is the claim?
7. What consumer or environment was used to verify it?

## Contract

```markdown
# <Surface>: compatibility matrix

## Surface and scope
The public API, package, CLI or contract in scope.

## Support categories
Supported, tested, best-effort and unsupported definitions.

## Matrix
One row per meaningful combination: surface version, platform/runtime,
dependency range, status and evidence.

## Deprecation and migration
Deprecated surfaces, replacement, removal target and migration notes.

## Evidence
Consumer test, CI job, environment, revision or date.

## Unsupported cases
Known failures, limits and what the consumer should do instead.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

A build is not a consumer test. Do not claim compatibility from a local build alone.

## Write it well

### When to create one

- a library, SDK, CLI or API has external consumers;
- several runtime, platform or dependency versions are supported;
- a breaking change, deprecation or migration is proposed;
- a design decision depends on consumer compatibility rather than only the implementation;
- support claims are made in docs, release notes or marketing.

Do not use a matrix as a substitute for a contract or a real consumer test.

### Structure and quality

- One row per meaningful combination; do not hide gaps in a note.
- Distinguish supported, tested, best-effort and unsupported.
- Record the exact version or revision, not "latest".
- Link the consumer test, CI job or environment for each claim.
- Keep the compatibility claim separate from the marketing promise.
- Keep deprecation, support and migration policy in their own sections.
- Update the matrix when the contract or supported range changes.

### Common failures

- claiming support from a build, not a consumer run;
- "works on my machine" as a compatibility row;
- omitting platform or runtime combinations that are known to fail;
- an unversioned "latest" claim;
- mixing deprecation, support and migration policy;
- using the matrix as a substitute for an API contract;
- a matrix that is never updated after release.

## Readiness checks

- Can a consumer find their version, platform and runtime?
- Is each combination marked supported, tested, best-effort or unsupported?
- Is each claim backed by a consumer test or observation?
- Are unsupported and best-effort cases explicit, with what to do instead?
- Is the deprecation and migration path clear?
- Is the date or revision recent enough to trust?
- Does the matrix agree with the contract and the release note?

## Handoff

The consumer needs the supported and unsupported combinations and the evidence, enough to decide whether to depend on the surface. The release owner needs the bounded claim, what may be claimed publicly, and any deprecation or migration commitment. See [handoff](../../../system/references/handoff.md).

## Example

```markdown
# invoice-sdk: compatibility matrix

## Support categories
Supported: tested in CI on every release. Best-effort: fixes accepted, not
tested. Unsupported: known to fail or not considered.

## Matrix
| SDK | Runtime | Platform | Status | Evidence |
| --- | --- | --- | --- | --- |
| 3.2.0 | Node 20, 22 | Linux, macOS | Supported | CI job `consumer-matrix`, run 4411, 2026-11-30 |
| 3.2.0 | Node 18 | Linux | Best-effort | Last passed 2026-09-02 |
| 3.2.0 | Bun 1.x | any | Unsupported | Streaming upload fails (issue 214) |

## Deprecation and migration
`createInvoice(options)` positional form deprecated in 3.0; removed in 4.0.
Migrate to the object form; see the 3.0 release note.
```
