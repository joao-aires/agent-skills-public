# Migrating existing installations

Use this guide to replace an older installation or update saved skill references. Application layout, accepted technology and tracker choices do not need to change.

## Update your installation

1. Preserve custom edits and identify the origin of existing copies or links.
2. [Build the desired plugins](installation.md#select-additional-bundles) into a new destination. Built packages include local and pinned upstream skills, resources and notices; source directories omit acquisitions.
3. Replace complete affected packages through the client's supported route. Remove superseded copies to avoid duplicate names; do not overlay new files onto old directories.
4. Update saved prompts, project instructions, automations and private resource links using the maps below and the [current ownership catalogue](maintainers/sources.md#plugin-ownership).
5. Confirm the selected skills are discoverable in the application workspace. Discovery establishes availability; correct agent behavior needs separate verification.

Building does not install or remove client plugins, configure tools or connect accounts. Preserve unrelated installations and settings. For current selection flags and client setup, use [Installation](installation.md).

## Work types and the define activity

`sdlc` 2.4.0 adds the work type as a third core concept and a new activity, `define`. No skill is renamed or removed in 2.4.0, so rebuild and replace the `sdlc` package and update saved prompts that relied on the old behavior:

| Previous behavior | Current owner |
| --- | --- |
| `plan` in Decide mode: whether to pursue work, its first slice and feasibility | `define`, which writes the PRD and stops at an accepted one. `plan` keeps milestones, readiness and breakdown, planned in rolling waves. |
| "Use plan to start a new product" | Start at `intake` or `define`; the [greenfield foundation path](../plugins/sdlc/skills/system/references/greenfield.md) begins with `define`. |
| A single feature or bug routed through `plan` | `intake`, then the route for its work type; only epics use `plan`. |
| Work orders and intake results without a work type | An optional `type` on the [work order](../plugins/sdlc/skills/system/references/ports/README.md#work-order), and `work_type`, `mode` and `route` on the intake result. Hosts that map tickets can carry the type as a Plane work item type, a GitHub issue type or a `type:` label. |

### Quality and security reviews

`sdlc` 2.5.0 renames two activities and narrows them to one job: a maintenance activity notices problems and raises work, and a delivery activity carries it out. No aliases are shipped, so rebuild and replace the `sdlc` package and update saved prompts and links:

| Previous name | Current owner |
| --- | --- |
| `improve` | [`run-quality-review`](../plugins/sdlc/skills/run-quality-review/SKILL.md) assesses the code and the running software and stops at work items with a quality goal. It no longer changes code: the work item goes to `intake` as an improvement, and `implement` builds it. |
| `harden` | [`run-security-review`](../plugins/sdlc/skills/run-security-review/SKILL.md) assesses code, configuration and data flows and stops at work items with the threat. Remediation goes through `intake` and `implement`, with `software-security`. |
| `plugins/sdlc/skills/improve/references/architecture-scan.md` | `plugins/sdlc/skills/run-quality-review/references/architecture-scan.md` |
| `plugins/sdlc/skills/harden/references/security-diff-review.md` | `plugins/sdlc/skills/run-security-review/references/security-diff-review.md` |

A prompt such as "improve the export performance" or "harden this endpoint" that names the change and its goal now starts at `intake` as an improvement. `fix` is now in the `implementation` phase, as the build step of the bug and emergency-fix routes.

## Conditor restructure

[Decision 0001](decisions/0001-conditor-restructure.md) renamed the collection and reshaped its core skills. No aliases are shipped, so rebuild and replace each complete package, then update saved prompts, project instructions and links with the tables below.

### Collection name

The collection is named **Conditor**. It was briefly published as Staff, which pointed at staff engineering, while the collection covers business strategy, product management, delivery and operations. Plugin names, skill names and install commands are unchanged: the marketplace still carries the repository name, `agent-skills-public`. When the marketplace is renamed, this section will list the new install commands. [Decision 0001](decisions/0001-conditor-restructure.md) records the reasons.

### Core skills

| Previous name | Current name |
| --- | --- |
| `activity-system` | `system`, which also owns the phase handoff matrix |
| `artifact-system` | `artifacts` |
| `refine` | `analyze`, for requirements analysis; deciding whether a ticket is ready is the new `intake` activity |
| `write-spec` | `analyze` in synthesize mode; the synthesis checklist is a reference of `analyze` |
| `develop` | No single replacement. Move through the phase activities (`plan`, `analyze`, `design`, `implement`, `test`, `review`), each with its own stopping point. A new product follows the [greenfield foundation path](../plugins/sdlc/skills/system/references/greenfield.md). The local implementation flow is a reference of `implement`, and the deferral ledger a reference of `system`. |
| `code-review` (upstream) | `review`, an authored activity that stops at findings; `test` still owns verification evidence. The acquired `tdd` still says "see the `code-review` skill"; acquired files are not edited, so an agent finds `review` by its description |
| `grill-with-docs`, `to-questionnaire` | `grill-me` for an explicit interview; `analyze` elicit mode for interviews grounded in project documents and for asynchronous questionnaires |
| `design-system` | `software-architecture` |
| `design-security` | `software-security` |
| `design-research` (frontend-development) | `ux-research` |

`run-compliance-assessment` keeps its name and is now an activity with its own stopping point. `grilling` stays, hidden from the slash-command list, because `grill-me` routes to it.

### Artifact guides become type references

The `guide-*` skills and the artifact contracts are merged into the `artifacts` skill. Each artifact type now has one reference that holds its contract, its writing guide, readiness checks and an example. Ask for the document by name, for example "write the ADR" or "draft the runbook"; the activity that writes it reads the reference. The architecture set is now the **software design description** (SDD), structured by the arc42 chapters, with the C4, sequence, state-machine and data-model views as its parts.

| Previous name | Current reference in `artifacts` |
| --- | --- |
| `guide-adr` | [Decision record](../plugins/sdlc/skills/artifacts/references/types/adr.md) |
| `guide-architecture-views` | [C4 view](../plugins/sdlc/skills/artifacts/references/types/c4-view.md) and [sequence view](../plugins/sdlc/skills/artifacts/references/types/sequence-view.md) |
| `guide-assurance-assessment` | [Assurance assessment](../plugins/sdlc/skills/artifacts/references/types/assurance-assessment.md) |
| `guide-compatibility-matrix` | [Compatibility matrix](../plugins/sdlc/skills/artifacts/references/types/compatibility-matrix.md) |
| `guide-data-model` | [Data model](../plugins/sdlc/skills/artifacts/references/types/data-model.md) |
| `guide-design-proposal` | [Design proposal](../plugins/sdlc/skills/artifacts/references/types/design-proposal.md) |
| `guide-design-spec` | [UX/UI design specification](../plugins/sdlc/skills/artifacts/references/types/design-spec.md) |
| `guide-ecr` | [ECR](../plugins/sdlc/skills/artifacts/references/types/ecr.md) |
| `guide-incident-record` | [Incident record](../plugins/sdlc/skills/artifacts/references/types/incident-record.md) |
| `guide-issue` | [Issue](../plugins/sdlc/skills/artifacts/references/types/issue.md) |
| `guide-postmortem` | [Postmortem](../plugins/sdlc/skills/artifacts/references/types/postmortem.md) |
| `guide-pr` | [Pull request](../plugins/sdlc/skills/artifacts/references/types/pr.md) |
| `guide-prd` | [PRD](../plugins/sdlc/skills/artifacts/references/types/prd.md) |
| `guide-product-feedback-analysis` | [Product feedback analysis](../plugins/sdlc/skills/artifacts/references/types/product-feedback-analysis.md) |
| `guide-readme` | [Repository README](../plugins/sdlc/skills/artifacts/references/types/repository-readme.md), with the [open-source patterns](../plugins/sdlc/skills/artifacts/references/types/repository-readme-open-source.md) companion |
| `guide-release-note` | [Release note](../plugins/sdlc/skills/artifacts/references/types/release-note.md) |
| `guide-research-report` | [Research report](../plugins/sdlc/skills/artifacts/references/types/research-report.md) |
| `guide-rfc` | [RFC](../plugins/sdlc/skills/artifacts/references/types/rfc.md) |
| `guide-roadmap` | [Roadmap](../plugins/sdlc/skills/artifacts/references/types/roadmap.md) |
| `guide-runbook` | [Runbook](../plugins/sdlc/skills/artifacts/references/types/runbook.md), with the [procedures](../plugins/sdlc/skills/artifacts/references/types/runbook-procedures.md) companion |
| `guide-state-machine` | [State machine](../plugins/sdlc/skills/artifacts/references/types/state-machine.md) |
| `guide-system-documentation` | [Software design description](../plugins/sdlc/skills/artifacts/references/types/sdd.md), with the [current-state mapping](../plugins/sdlc/skills/artifacts/references/types/sdd-current-state-mapping.md) companion |
| `architecture-set` (artifact) | [Software design description](../plugins/sdlc/skills/artifacts/references/types/sdd.md) |
| New-application flow of the former end-to-end activity | [Greenfield foundation path](../plugins/sdlc/skills/system/references/greenfield.md) in `system` |

`kind: guide` is retired from the metadata vocabulary. The generated guide registry is replaced by the type tables in the [artifact catalog](../plugins/sdlc/skills/artifacts/references/catalog.md).

### Strategy consolidation

The `strategy` plugin keeps its activities and folds its supporting skills into references. Update saved prompts and links; no alias is shipped, so rebuild and replace the complete package.

| Former | Use instead |
| --- | --- |
| `craft-competitive-analysis` | The [competitive analysis guide](../plugins/strategy/skills/run-market-scan/references/competitive-analysis-guide.md), a reference of `run-market-scan` |
| `craft-strategy-brief` | The [strategy brief guide](../plugins/strategy/skills/business-strategy/references/strategy-brief-guide.md), a reference of `business-strategy` |
| `test-assumptions` | [validate-idea](../plugins/strategy/skills/validate-idea/SKILL.md) in experiment mode; triage mode keeps the former premise check |

### Implementation preparation

`plan` breaks a milestone into slices and tickets in the work-order shape and records them in the project plan. Preparation inside one ticket stays with `implement`, through the [preparation method](../plugins/sdlc/skills/system/references/implementation-preparation.md). Update saved prompts that asked `plan` to order the tasks inside a single change: ask `implement` for an implementation breakdown and say where it should stop.

### Repository pages

| Previous page | Current page |
| --- | --- |
| `docs/architecture.md` | [Concepts](concepts.md), which also took over the conceptual sections of the metadata page |
| `docs/metadata.md` (metadata contract) | [Metadata reference](maintainer-reference.md#metadata): allowed values and validation rules only |

## Plugin package split

Choose replacements for the capabilities you use. Plugin-qualified invocations change with their owning package: for example, `/development-workflow:test` becomes `/sdlc:test` where supported. Most skill names remain the same; use [Local skill naming](#local-skill-naming) for renames.

| Previous bundle | Replacement choices |
| --- | --- |
| development-workflow | sdlc; backend-development, documentation and development-tooling for their respective capabilities |
| business-strategy | strategy |
| application-operations | sdlc; operations-platforms for JVM, Kubernetes and AKS expertise |
| web-frontend | frontend-development; frontend-reactjs-development or frontend-native-development for matching implementations |
| python-backend | backend-python-development |
| ai-development with combined methods and implementation | ai-development for generic methods; ai-python-development, ai-adk-development or ai-langchain-development for selected implementations |
| visual-communication | visualization |

The ai-development plugin keeps its package name but contains only generic methods. Replace its complete directory to remove stale technical skills. The default build contains sdlc alone; select additional capabilities explicitly.

## Local skill naming

Update saved references to renamed local skills. Upstream names remain unchanged, and duplicate aliases are not shipped. These are guidance names, not instructions to rename application code or change test frameworks.

| Previous local name | Current name |
| --- | --- |
| `project-bootstrap`, `maintain-project-foundations` | `project-conventions` |
| `build-consistent-frontend` | `frontend-conventions` |
| `build-python-backend` | `backend-conventions` |
| `design-interactions`, `interaction-design` | `interface-design` |
| `interface-craft`, `interface-quality`, `visual-design` | `interface-design` |
| `write-scannable-documentation`, `write-project-documentation` | `technical-writing` |
| `document-software-architecture`, `architecture-documentation`, `system-mapping` | The software design description reference in `artifacts` for current-state architecture documentation and artifact creation; `software-architecture` for proposed architecture |
| `documentation-writing` | `technical-writing` |
| `engineering-workspace` | `artifacts` storage references (`coordination`, `filesystem`, `providers`) |
| `reliability-design` | `software-architecture` reliability reference |
| `delivery-pipelines` | `ci-cd-pipelines` for pipeline design; `release` for the authorized action |
| `plan-application-capacity`, `optimize-application-cost` | `analyze-capacity-cost` |
| `credential-lifecycle`, `vulnerability-management` | `run-security-maintenance` |
| `postmortem-facilitation`, `postmortem-followup` | `run-postmortem` |
| `compliance-design`, `gdpr-readiness`, `soc2-readiness` | `run-compliance-assessment` |
| `operational-housekeeping` | `run-operations-review` |
| `runbook-engineering` | The runbook reference in `artifacts` |
| `runbook-authoring` | The runbook reference in `artifacts` |
| `observability-operations` | `software-architecture` observability guidance |
| `protect-and-restore-data` | The runbook reference in `artifacts` plus `software-architecture` continuity design |
| `deliver-reliable-changes` | `test` (verification and completion evidence) |
| Upstream `implement` | Local `implement` activity; upstream source link in the plugin README, no copied body |
| `workflow-help` | `system` (help mode) |
| `engineering-artifacts` | `artifacts` |
| `documentation-conventions` | No direct replacement. Placement and home resolution move to `artifacts`; the project-specific artifact home map is established by `setup` and `project-conventions`. |
| `test-end-to-end` | `testing-journey` |
| `test-application-performance` | `performance-testing` |
| `test-application-resilience` | `testing-resilience` |
| `build-evaluated-ai` | `ai-development` |
| `build-delivery-pipelines` | `ci-cd-pipelines` for pipeline design; `release` for the authorized action |
| `design-secure-features` | `software-security` |
| `contribute-code` | `git-contributions` |
| `architecture-diagraming` | `architecture-diagramming` |
| Standalone `backup-recovery` | The runbook reference in `artifacts` plus `software-architecture` continuity design |
| Standalone `cicd-release-management` | `ci-cd-pipelines` for pipeline design; `release` for the authorized action |

The documentation plugin now carries cross-type technical writing and prose editing only. Architecture documentation lives in the software design description reference in `artifacts`, for current-state explanation, artifact creation and review; `software-architecture` keeps proposed architecture.

The separately acquired Anthropic `frontend-design` entry point is also retired from frontend-development. It is replaced by `interface-design` for applicable design work, with [visual craft](../plugins/frontend-development/skills/interface-design/references/visual-craft.md) loaded conditionally when an open creative direction warrants it. This is a migration of the packaged capability, not a rename of the upstream project's original skill.

## AI implementation names and resource paths

The generic ai-development package contains ai-development, ai-testing and ai-operations. For the specific implementations, use ai-deepeval-testing and python-ai-observability in ai-python-development. Requests for the generic names select the disciplines rather than a Python SDK integration.

| Previous package/path | Current package/path |
| --- | --- |
| `ai-python-development/skills/ai-testing` | `ai-python-development/skills/ai-deepeval-testing` |
| `ai-python-development/skills/ai-operations` | `ai-python-development/skills/python-ai-observability` |
| `ai-development/skills/build-evaluated-ai/references/evaluation-references.md` or `ai-development/skills/ai-development/references/evaluation-references.md` | `ai-development/skills/ai-testing/references/evaluation-references.md` |

For other moved resources, locate the owning skill in the [catalogue](maintainers/sources.md#plugin-ownership) and update private links to its current package. Selected quality-tool, local-environment, workflow/registry, telemetry-backend and browser-driver references belong to development-tooling; generic methods no longer contain those implementation instructions.

## Legacy links

The legacy helper supports local symlink installations from this checkout:

```bash
./scripts/sync_skills.py status
./scripts/sync_skills.py sync
```

It repairs managed unchanged-name links, including broken links to old `skills/` or package paths, while preserving unrelated entries. It adds local skills only, requires the checkout to remain in place and does not migrate renamed basenames, copied directories or other checkouts. Inspect and clean up those entries manually. New installations should use complete built plugins.

## Security ownership

Security and privacy design belongs to `sdlc`'s [software-security](../plugins/sdlc/skills/software-security/SKILL.md); recurring security work belongs to [run-security-maintenance](../plugins/sdlc/skills/run-security-maintenance/SKILL.md). Retain optional identity/access and specialist depth by capability. Replace the previous installation rather than overlaying files so a former security skill is removed; otherwise two copies may be discovered. No identity provider, account or live credential configuration is migrated.

## Committed upstream snapshots

Upstream skills are committed inside their owning plugin folders. The build command stays the same and uses those snapshots without fetching repositories; its old `--cache` option is removed. Snapshot acquisition and updates now use Agent Depot, with explicit artifact commits and destinations in `agent-depot.json` and file identities in `agent-depot.lock.json`. These replace `upstream.lock.json`. See [upstream maintenance](maintainer-reference.md#upstream-snapshots) before changing a managed folder.

Continue loading complete built bundles, since raw acquired skills do not yet contain the collection’s adaptations or generated notices. The legacy skills-only helper continues to expose authored skills only. Rebuild bundles when updating; avoid overlaying them onto edited client installations.

## Upstream SDLC review

The acquired SDLC set was reviewed against the local activity, artifact and method model.

| Former | Use instead |
| --- | --- |
| `agents-md` | [Project conventions](../plugins/sdlc/skills/project-conventions/references/repository-instructions.md) |
| `implement-spec` | [implement](../plugins/sdlc/skills/implement/SKILL.md) with optional parallel increments in [implementation preparation](../plugins/sdlc/skills/system/references/implementation-preparation.md) |
| `improve-codebase-architecture` | [run-quality-review](../plugins/sdlc/skills/run-quality-review/SKILL.md) with optional [architecture scan](../plugins/sdlc/skills/run-quality-review/references/architecture-scan.md) |
| `to-spec` | [analyze](../plugins/sdlc/skills/analyze/SKILL.md) in synthesize mode |
| `property-based-testing` | [Property-based testing reference](../plugins/sdlc/skills/test/references/property-based.md) |
| `differential-review` | [Security diff review reference](../plugins/sdlc/skills/run-security-review/references/security-diff-review.md) |
| `research` | Local [research](../plugins/sdlc/skills/research/SKILL.md) |
| `domain-modeling` | Local [domain modeling](../plugins/sdlc/skills/domain-modeling/SKILL.md) |
| `prototype` | Local [prototype](../plugins/sdlc/skills/prototype/SKILL.md) |
| `retro` | Local [retro](../plugins/sdlc/skills/retro/SKILL.md) |
| `handoff` | Moved to [documentation](../plugins/documentation/skills/handoff/SKILL.md) |
| `writing-for-agents` | Moved to [documentation](../plugins/documentation/skills/writing-for-agents/SKILL.md); the documentation bundle now owns agent-instruction craft |

`writing-for-agents` keeps its upstream body, source pin, license and native controls. Its destination, packaging plugin and `pack: craft` labels now follow the documentation package; rebuild both `sdlc` and `documentation` so the old copy is removed and the new owner is discovered.

Structural renames:

| Former | Current |
| --- | --- |
| `system-design` | [software-architecture](../plugins/sdlc/skills/software-architecture/SKILL.md) |
| `system-documentation` + `guide-architecture-set` | [Software design description reference](../plugins/sdlc/skills/artifacts/references/types/sdd.md) |
| `guide-c4-view` + `guide-sequence-view` | [C4 view](../plugins/sdlc/skills/artifacts/references/types/c4-view.md) and [sequence view](../plugins/sdlc/skills/artifacts/references/types/sequence-view.md) references |
| `runbook` | [Runbook reference](../plugins/sdlc/skills/artifacts/references/types/runbook.md) |
| `security-and-privacy-design` + `security-auth-development` | [software-security](../plugins/sdlc/skills/software-security/SKILL.md) |
| `security-maintenance` | [run-security-maintenance](../plugins/sdlc/skills/run-security-maintenance/SKILL.md) |
| `compliance-readiness` | [run-compliance-assessment](../plugins/sdlc/skills/run-compliance-assessment/SKILL.md) |
| `capacity-and-cost` | [analyze-capacity-cost](../plugins/sdlc/skills/analyze-capacity-cost/SKILL.md) |
| `operations-review` | [run-operations-review](../plugins/sdlc/skills/run-operations-review/SKILL.md) |
| `incident-response` | [run-incident-response](../plugins/sdlc/skills/run-incident-response/SKILL.md) |
| `production-readiness` | [run-production-readiness-review](../plugins/sdlc/skills/run-production-readiness-review/SKILL.md) |
| `dependencies` | [run-dependency-maintenance](../plugins/sdlc/skills/run-dependency-maintenance/SKILL.md) |
| `learn-from-product-feedback` | [run-product-feedback-analysis](../plugins/sdlc/skills/run-product-feedback-analysis/SKILL.md) in `sdlc` |
| `product-management` | [product-direction](../plugins/sdlc/skills/product-direction/SKILL.md) in `sdlc`; removed from `strategy` with no alias, so rebuild and reinstall |
| `business-opportunity-analysis` | Retired; use [business-strategy](../plugins/strategy/skills/business-strategy/SKILL.md) |
| `postmortem` | [run-postmortem](../plugins/sdlc/skills/run-postmortem/SKILL.md) |
| `resilience-testing` | [testing-resilience](../plugins/sdlc/skills/testing-resilience/SKILL.md) |
| `journey-testing` | [testing-journey](../plugins/frontend-development/skills/testing-journey/SKILL.md) in `frontend-development` |

`data-recovery` and `observability` are retired. Recovery design lives in `software-architecture/references/reliability-disaster-recovery.md`, recovery procedures in the runbook reference in `artifacts`, and readiness evidence in `run-production-readiness-review`. Observability design lives in `software-architecture/references/observability-and-monitoring.md`; incident response owns response and operations review owns recurring hygiene.

Rebuild bundles rather than overlaying an old installation.

## Repository documentation paths

The repository's own guides moved from `documentation/` to `docs/`. Relative links inside the repository were updated in the same change. External bookmarks or copied links need the new paths:

| Previous path | Current path |
| --- | --- |
| `documentation/` | `docs/` |
| `documentation/start-here.md` | `docs/usage.md` |
| `documentation/railway-analogy.md` | Removed; `docs/concepts.md` explains composition and fallback |
| `documentation/maintainers/capability-expansion.md` | Removed; `docs/maintainers/sources.md` and the maintainer guide own current decisions |
| `documentation/maintainers/guidance-audit.md` | Removed; `skill-authoring` and the maintainer guide own the authoring rule |

### Simplified reader path

The documentation is now the README plus three pages: concepts, usage and reference. Bookmarks to the removed pages need the new paths:

| Previous page | Current page |
| --- | --- |
| `docs/sdlc.md` (SDLC coverage) | [Concepts](concepts.md) for phases and work types, [usage](usage.md) for the scenarios, [reference](reference.md) for activities by phase and the roles table |
| `docs/sdlc-reference.md` (skills by area) | [Skills explorer](skills-map.html) and the [reference](reference.md#more-lookups); upstream techniques in the [source catalogue](maintainers/sources.md) |
| `docs/artifact-workflow.md` | [Usage: where things live](usage.md#where-things-live), the [reference](reference.md#documents-and-homes) and the `artifacts` skill |
| `docs/factory.md` | [Concepts](concepts.md#how-does-conditor-fit-a-software-factory) and the [reference](reference.md#software-factory) |
| `docs/evidence.md` | [Evaluation suite](../evals/README.md) |
| `docs/creative-interface.md` | `creative-interface.md` in the `frontend-development` plugin |
| `docs/metadata.md` | [Maintainer guide: metadata](maintainer-reference.md#metadata) |
| `docs/maintainers/upstreams.md` | [Maintainer guide: upstream snapshots](maintainer-reference.md#upstream-snapshots) |
| `docs/maintainers/adding-stack-support.md` | [Maintainer guide: add stack support](maintainer-reference.md#add-stack-support) |
| `docs/maintainers/releases.md` | [Maintainer guide: releases](maintainer-reference.md#releases) |

Plugin package names, skill names and project artifact paths are unaffected. A project's own `documentation/` folder remains a valid project convention; this change applies only to this repository.
