---
name: setup
description: >-
  Establishes or repairs a project's foundations: commands, layout, and where documents and work items live.
  Use for "set up this repo", adopting a repository, or commands that fail on a clean checkout.
user-invocable: true
metadata:
  kind: activity
  domain: development
  phase: planning
  scope: generic
  invocation: both
---

# Setup

Establish or repair the technical foundations a project needs, and stop at the requested foundation change with its evidence.

Read [system](../system/SKILL.md) for scope and stopping point. Read [git-contributions](../git-contributions/SKILL.md) before foundation writes. Read [project-conventions](../project-conventions/SKILL.md) for repository foundations and working commands.

For writing the artifact this activity produces, read [repository README reference](../artifacts/references/types/repository-readme.md) for structure, conventions and review.

Setup is technical foundation work, not a substitute for product discovery. Before architecture-dependent writes, establish the intended usage, bounded journey and material platform/licensing/budget constraints. For a rough idea needing end-to-end development, use the [greenfield foundation path](../system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline) within the requested scope. A setup-only request does not authorize feature implementation or an unsolicited full business study.

## At a glance

- **First:** name the foundations asked for as the focus and where they are recorded, then run the [expertise search](../system/references/composition.md#search-expertise-per-section) with these subjects: CI and delivery, artifacts and recovery, each README and contributor-doc section, and the stack. Show the list and load what applies.
- **Produces:** the requested foundations: README, `CONTRIBUTING.md`, the artifact home map, accepted choices and working commands. For a new product whose design is not accepted yet, only the documents, with the commands marked as planned.
- **Stops at:** the foundation change with its evidence. It builds no feature and writes no agent instruction file.
- **Next:** Load the route's next step when `intake` put `setup` on a route; otherwise load the `intake` skill, which states the route for the product or feature work that follows.

## Establish useful foundations

Use project-conventions to discover the repository, accepted stack, commands, identity model, environments and critical journey.

| Project context | Foundation work |
| --- | --- |
| New product on an epic's route, design not accepted yet | Write the documents only, as the [greenfield path](../system/references/work-types.md#the-path) lists them: the README and `CONTRIBUTING.md`, proposed, with planned commands marked, and the artifact home map. Choose no stack and create no manifest, configuration or application file: `design` decides the stack, and the first ticket builds the skeleton. |
| New project whose stack the user or an accepted design has settled | Establish useful foundations for the requested first slice. Satisfy the [applicable foundation contract](../project-conventions/SKILL.md#complete-new-project-foundations), including authored onboarding, checks/tests, packaging and delivery artifacts. |
| Existing project | Preserve working foundations, identify missing context and address the requested gaps without restructuring the application. |

## Select a durable engineering workspace (only if not already configured)

During setup or adoption, use [engineering workspace](../artifacts/references/storage/coordination.md) to establish or confirm the chosen home and its portable discovery pointer. Apply its storage choice and access rules, including an inline-only preference. Surface any unresolved storage choice while completing unrelated authorized foundations.

## Establish the repository artifact home map

Use the [`artifacts`](../artifacts/SKILL.md) skill and its [artifact homes](../artifacts/references/homes.md) to establish or verify where durable repository artifacts live. Record the map in `docs/README.md` or `docs/artifact-homes.md` and link it from the README, covering the artifact types the project actually uses: README, guides, product brief, software design description, ADRs, API reference, runbooks, release notes, code and tests.

For each type, record the authoritative home, owner, update trigger and access boundary. Start with what exists. Do not create empty folders or a theoretical documentation portfolio. If an established map already exists, verify it instead of replacing it. This map is the repository’s one-stop shop for artifact placement. The generic method stays in the artifact system.

Every routed piece of work keeps its state in its [work record](../system/references/work-record.md), so the map must give each work record a home. When the project has no tracker, record the repository home for issues (by default `docs/issues/`); when it has no engineering workspace, record the one for research reports (by default `docs/research/`). Create a folder only when a record goes in it.

When the project has a tracker or a wiki, the map also says how it is used. Read what is connected first, then ask only what it does not show:

- **Tracker:** the project or board, which status means ready, in progress, in review and done, how the work type is marked (an item type or a label), and whether agents may create and move items.
- **Wiki:** which documents live there rather than in the repository, and who updates them.

Name a tracker or wiki you cannot reach as not connected. Do not set one up unless the user asks.

## Write no agent instruction files

Setup does not create or extend `AGENTS.md`, `CLAUDE.md` or any other agent instruction file. Such a file loads into every session and turns one run's choices into standing instructions. Whether the project has one is the owner's decision. The conventions setup establishes, such as commands, the artifact home map and the accepted stack, go in the project's documentation: the README, `CONTRIBUTING.md` and the docs home map. When an instruction file already exists, read it and leave it as it is unless the user asks for a change.

## Connect the foundations

Connect the foundations into a usable development path. A contributor should be able to obtain the required configuration, install dependencies, start the application and run its checks using the documented commands. Where persistence is part of the slice, include how the local data store is prepared and how schema changes are applied. Use sample configuration that explains required values without containing secrets.

Ask about consequential product/platform choices, such as the stack, before writing anything that depends on them. If the client's question tool is unavailable or the question comes back cancelled, ask in plain text with the options and a recommendation, and stop: [a cancelled question is not an answer](../system/references/transitions.md#when-the-question-tool-is-unavailable). Then record the accepted choices and working commands in the README, `CONTRIBUTING.md` or the docs home map. Run the available startup, migration and test paths far enough to expose missing dependencies or mismatched configuration. Distinguish artifacts prepared for a future target from a path actually exercised on that target. Name unresolved targets, missing prerequisites and unavailable tools.

## Stopping point

Setup does not establish that an application feature is complete. Building the application moves through the phase activities; a new product follows the [greenfield foundation path](../system/references/work-types.md#the-greenfield-path-an-epic-that-builds-a-baseline). When setup is done, [ask before moving on](../system/references/transitions.md#ask-before-moving-on): show the foundations and where they are recorded. When `intake` put setup on a route, name that route's next step. Otherwise say that the next piece of work, such as building the product, starts at [`intake`](../intake/SKILL.md), which states its route before any code. Ask whether to continue there or change something. A request that arrives in the same session after setup still goes through intake.

## Composition

- **Stack.** For the idioms, commands and failure modes of the affected technology, use installed stack expertise when it is available.
- **Communication.** For the README and contributor documentation, use installed technical writing expertise when it is available.
- **Operations platform.** For the chosen provider's CI, artifact, registry and environment mechanics, use installed operations platform expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point.
