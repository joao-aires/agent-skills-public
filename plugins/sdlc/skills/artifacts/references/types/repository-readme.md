# Repository README and developer guide: the repository's front door

A **repository README** is the entry document for a repository. With `CONTRIBUTING.md` it forms the **developer guide**: the README says what the project is and how to run it, and CONTRIBUTING says how to build, test and contribute. The pair may be written before code exists. It helps a new reader understand what the project is, whether it is for them, how to start and where the authoritative knowledge lives. It must describe the actual system accurately. It is an entry point, not a second architecture description, API reference or runbook.

| Field | Value |
| --- | --- |
| Set | Standing document (entry point; with CONTRIBUTING, the developer guide) |
| Standard | None; this reference is the shape. It follows GitHub's README conventions and uses an SPDX license identifier. |
| Answers | What is this project, is it for me, how do I get it running, and how do I contribute? |
| Absorbs | Developer onboarding, local environment setup, branch and review workflow, coding conventions summary, quickstart, prerequisites, development commands, documentation map, support route, project status and limits, license statement and, for public repositories, the demo, rationale and comparison |
| Default home | The repository root; component READMEs live beside their component |
| Status | `proposed` until the quickstart is verified at the current revision, then `accepted` |
| Written by | `setup`, before the first code for a new product; updated by any change that alters setup, commands, workflow or status |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A reader who has just arrived must be able to answer:

1. What is this project, and what problem does it solve?
2. Who is it for, and what is its current status?
3. What do I need before I can run it?
4. How do I install, start, test, build and reset it?
5. Where do I find the product intent, architecture, decisions, guides, runbooks and contribution notes?
6. Where do I report a problem or contribute?
7. What is explicitly unsupported or not production-ready?
8. How does it differ from the alternatives I already know?

## Contract

```markdown
# <Project>

One paragraph: purpose, audience, status and the outcome the project provides.

## Quickstart
Prerequisites, install, start and verify in the fewest correct steps.

## What it does
The useful user or system outcome, without marketing claims.

## Documentation map
Links to product, architecture, decisions, guides, reference, operations and contribution docs.

## Development
Test, build, migrate, reset and quality-check commands.

## Support and contribution
Issue route, contribution guide and support boundary.

## Status and limits
Current maturity, unsupported paths and known limitations.

## License
SPDX identifier and link, or an explicit statement that no license is declared.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

Section rules:

- **Purpose and audience.** Explain the problem and who the project serves. Avoid vague claims such as "seamless" or "production-ready."
- **Quickstart.** Give the shortest path that works from a clean checkout or a supported package manager. State prerequisites before the first command and the expected result after it. If installation needs an account, a cloud service or a paid dependency, say so before the command. Verify the commands at the current revision.
- **What it does.** Describe the useful outcome, not a feature inventory. Link deeper explanation; do not duplicate it.
- **Documentation map.** Link the repository artifact home map or docs index, grouped by reader need rather than by folder.
- **Development.** Include test, build, lint, migration, reset and quality-check commands, so a contributor can run them without reading CI configuration. Keep secrets out of examples.
- **Support and contribution.** Link the contribution guide, first-issue route and issue tracker, and say what each channel is for. Do not invent a support commitment or a response time.
- **Status and limits.** Say whether the project is a prototype, internal tool, beta or supported product, which platforms and versions it supports, and what is explicitly unsupported.
- **License.** Give the SPDX identifier and a link to the license file. Do not copy the license text, and do not imply a license that is absent. If no license is declared, say so explicitly.

### Public repository additions

A public repository that seeks users or contributors has a second job: help the right reader choose it and start without a guided tour. Add this material where it is true and useful. It is not required for an internal or component README, and it does not relax the evidence rules above.

```markdown
<One honest demo image or short recording, with a caption and a text description.
Omit it when the outcome is not visual.>

## Why this exists
The problem, the constraint that made the obvious approach insufficient, and the
outcome the project provides. Link the longer rationale or decision record.

## How it compares
The real alternatives a reader is likely to know, when each fits, and the
tradeoff the reader accepts by choosing this project. No disparagement and no
unsupported benchmark.

## Architecture at a glance
A small diagram or three to five responsibility and flow bullets, with a link to
the architecture authority.
```

### Developer guide: CONTRIBUTING

`CONTRIBUTING.md` sits beside the README at the repository root. It holds what a contributor needs once they have decided to work on the project. It links the README for purpose and quickstart instead of repeating them.

```markdown
# Contributing to <project>

## Before you start
Prerequisites, accounts and access a contributor needs; where to ask questions.

## Set up and run
Clone, install, configure and run locally; expected output; how to reset.

## Build, test and check
The exact commands for build, tests, lint and the checks CI runs.

## Work on a change
Branch and commit conventions, where change records and tickets live, how review works and what a pull request must contain.

## Conventions
The project's coding, naming and documentation conventions, or links to them.

## Where knowledge lives
Links to the standing documents: requirements, design description, ADRs, API specification, test plan and project plan.
```

### Before code exists

For a new product, `setup` writes the pair at the start, marked `proposed`. Each section states the intended workflow and toolchain from accepted decisions, and marks commands that do not run yet as planned. The README's status says that no runnable build exists. As each milestone lands, the activity that makes a planned command real updates the section and verifies it. The pair becomes `accepted` when a contributor can go from a clean checkout to a passing check with the stated commands.

## Write it well

Lead with the useful outcome. Keep the README scannable, with headings readers will search for, real code fences and copyable commands. Use GFM and accessible link text, and avoid emoji clutter. Include a logo only if it helps recognition and has a clear source.

Keep the root README to the repository entry path. Put component-specific commands and exceptions in component READMEs. Link the [software design description](sdd.md), API reference, [runbooks](runbook.md), [release notes](release-note.md) and guides rather than copying them, and keep only the entry-level summary here. Update the README when the startup path, prerequisites, documentation map, demo, supported status or relevant alternatives change.

For a public or open-source repository, apply these points and read the [open-source README patterns](repository-readme-open-source.md), a review of five widely used READMEs and the limits of their patterns:

- **Above the fold.** Put the project name, a one-sentence outcome, the intended audience and the current status in the first screen. The outcome is what the reader can now do or stop doing, not the technology used. "A local-first issue tracker for small teams that need offline edits and an auditable sync history" is more useful than "A modern, powerful platform for collaborative work."
- **Demo.** Include one when the outcome is visual or hard to state in prose. Show the current product at a stated revision, label a mockup or prototype as such, avoid staged data that implies a missing capability, keep the file small and give alt text plus a description of what it proves. Remove or refresh a demo that no longer matches the product.
- **Why this exists.** Explain the problem and the constraint, not the origin story. If the project makes a narrow workflow fast, say so even if it can do more. A broad audience claim with a narrow feature set reads as marketing.
- **Comparison.** Name the alternatives a reader is likely to know and say when each is the better choice. Use a table only when the options share comparable dimensions. Link the method, environment and revision behind any performance claim.
- **Architecture at a glance.** Show the main responsibilities, data flow and trust boundaries at a level that helps a reader place the project. The architecture authority owns the detail.
- **Catchy but honest.** Specificity earns attention; proof keeps it. A useful first line can be tested: "fast" cannot, "indexes a million records on a laptop in under a minute" can, if it was measured.

| Do | Don't |
| --- | --- |
| Name a concrete outcome and the reader who gets it | Use superlatives that no reader can verify |
| Show proof: a demo, a command, a revision, a measured result | Invent social proof, logos, user counts or testimonials |
| Compare with real alternatives and state when each fits | Attack a competitor or copy its marketing framing |
| Use a badge for a live signal the reader needs | Build a badge wall or use badges as decoration |
| Say what is not supported | Imply production readiness the project has not earned |
| Keep the first sentence short enough to quote | Copy the website's launch copy into the repository |

Include a badge only when it answers a reader question, such as build state, released version, supported runtime or license. Use a live, resolvable signal, keep the set short and near the top, and remove stale badges. A badge is a claim, not decoration.

Common failures:

- a README that describes the vision but not how to run the project;
- prerequisites discovered only after failure;
- commands that no longer work;
- a second architecture or API reference inside the README;
- no status, limitations or supported platform and version;
- a long feature list with no user outcome;
- license, contribution and changelog text duplicated instead of linked;
- a missing license state left ambiguous or invented;
- broken relative links or missing images;
- a demo that no longer matches the product or was never real;
- a comparison that names competitors without saying when they are the better choice;
- a badge wall that signals activity instead of fitness;
- an adoption claim copied from a launch page and unsupported by the repository.

## Readiness checks

Read the README and CONTRIBUTING as a new contributor:

- Do you know what the project is, who it is for and whether it is for you?
- Can you go from a clean checkout to a working result with the stated prerequisites and expected output?
- Do you know where to find deeper knowledge, and do the links resolve?
- Do the commands, paths and images match the current revision?
- Are unsupported paths and limits clear?
- Does CONTRIBUTING give the exact build, test and check commands, and are planned commands marked as planned?
- Does CONTRIBUTING link the standing documents instead of repeating them?
- Is the license state explicit?
- For a public repository: is the demo current, honest and explained, and do you know why the project exists and how it differs from the alternatives you know?
- Are comparison and performance claims supported by a linked method?

A README that only lists technologies, repeats starter text or presents a stale demo is not a front door. A README that documents a command that no longer works is worse than a short README that points to the current setup guide. An honest limitation is more useful than a polished claim the repository cannot support.

## Handoff

The new contributor needs the purpose, quickstart, documentation map, development path, support route and status and limits. For a public repository, they must also be able to judge fit and find an honest demonstration. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

```markdown
# ledgerlite

A local-first ledger for freelancers who track invoices offline and sync to a
shared accountant view. Status: beta; used by two pilot teams.

## Quickstart
Requires Node.js 22 and pnpm 9.
pnpm install && pnpm dev
Expected: the app opens at http://localhost:5173 with a sample ledger.

## Development
pnpm test (unit), pnpm e2e (browser), pnpm db:reset (wipe local data).

## Status and limits
Beta. Multi-currency and mobile are not supported.

## License
MIT. See LICENSE.
```

## Sources and fit

This reference is original to the repository. Its reader questions and entry-level scope are informed by [GitHub: about READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) and [GitHub: best practices for repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories); [Google Technical Writing One: documents](https://developers.google.com/tech-writing/one/documents) for audience, scope and opening with the key point; and [Write the Docs: documentation principles](https://www.writethedocs.org/guide/writing/docs-principles/) for skimmable, current content. The adoption guidance is a local synthesis recorded in the [open-source README patterns](repository-readme-open-source.md). It is a local contract, not a GitHub requirement.
