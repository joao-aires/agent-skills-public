---
name: setup
description: >-
  Activity that establishes or repairs a project's technical foundations and stops at the
  requested foundation change with its evidence: working commands, accepted constraints,
  repository layout, the artifact home map and a useful first slice. Applies when a new
  repository is started, an existing one is adopted, commands do not work from a clean
  checkout, or foundations need repair.
user-invocable: true
disable-model-invocation: true
metadata:
  kind: activity
  domain: development
  phase: planning
  scope: generic
  invocation: user
---

# Setup

Establish or repair the technical foundations a project needs, and stop at the requested foundation change with its evidence.

Read [system](../system/SKILL.md) for scope and stopping point. Read [git-contributions](../git-contributions/SKILL.md) before foundation writes. Find delivery expertise for CI, artifact and recovery decisions, and for each section of the README and instructions you write, with the [expertise rule](../system/references/composition.md#search-expertise-per-section). Read [project-conventions](../project-conventions/SKILL.md) for repository foundations and working commands.

For writing the artifact this activity produces, read [repository README reference](../artifacts/references/types/repository-readme.md) for structure, conventions and review.

Setup is technical foundation work, not a substitute for product discovery. Before architecture-dependent writes, establish the intended usage, bounded journey and material platform/licensing/budget constraints. For a rough idea needing end-to-end development, use the [greenfield foundation path](../system/references/greenfield.md) within the requested scope. A setup-only request does not authorize feature implementation or an unsolicited full business study.

## Establish useful foundations

Use project-conventions to discover the repository, accepted stack, commands, identity model, environments and critical journey.

| Project context | Foundation work |
| --- | --- |
| New project | Establish useful foundations for the requested first slice. Satisfy the [applicable foundation contract](../project-conventions/SKILL.md#complete-new-project-foundations), including authored onboarding, checks/tests, packaging and delivery artifacts. |
| Existing project | Preserve working foundations, identify missing context and address the requested gaps without restructuring the application. |

## Select a durable engineering workspace (only if not already configured)

During setup or adoption, use [engineering workspace](../artifacts/references/storage/coordination.md) to establish or confirm the chosen home and its portable discovery pointer. Apply its storage choice and access rules, including an inline-only preference. Surface any unresolved storage choice while completing unrelated authorized foundations.

## Establish the repository artifact home map

Use the [`artifacts`](../artifacts/SKILL.md) skill and its [artifact homes](../artifacts/references/homes.md) to establish or verify where durable repository artifacts live. Record a short pointer in `AGENTS.md` and the full map in `docs/README.md` or `docs/artifact-homes.md`, covering the artifact types the project actually uses: README, guides, product brief, software design description, ADRs, API reference, runbooks, release notes, code and tests.

For each type, record the authoritative home, owner, update trigger and access boundary. Start with what exists. Do not create empty folders or a theoretical documentation portfolio. If an established map already exists, verify it instead of replacing it. This map is the repository’s one-stop shop for artifact placement. The generic method stays in the artifact system.

When work spans sessions before or across changes, such as a new product defining its standing documents, also record in `AGENTS.md` where the project's [engagement state](../system/references/engagement-state.md) lives (by default `docs/engagement-state.md`) and that a new session reads it, with the artifact home map, before starting. Create the file only when there is state to record.

Connect the foundations into a usable development path. A contributor should be able to obtain the required configuration, install dependencies, start the application and run its checks using the documented commands. Where persistence is part of the slice, include how the local data store is prepared and how schema changes are applied. Use sample configuration that explains required values without containing secrets.

Ask about consequential product/platform choices, then record the accepted choices and working commands in existing instructions/docs. Run the available startup, migration and test paths far enough to expose missing dependencies or mismatched configuration. Distinguish artifacts prepared for a future target from a path actually exercised on that target. Name unresolved targets, missing prerequisites and unavailable tools.

Setup does not establish that an application feature is complete. Building the application moves through the phase activities; a new product follows the [greenfield foundation path](../system/references/greenfield.md). When setup is done, [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the foundations and where they are recorded, and ask whether to continue to the next activity, usually `plan`, or change something.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Communication.** For the README and contributor documentation, use installed technical writing expertise when it is available.
- **Operations platform.** For the chosen provider's CI, artifact, registry and environment mechanics, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
