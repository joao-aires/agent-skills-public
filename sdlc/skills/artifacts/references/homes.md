# Artifact homes: where an artifact lives

A **plane** is the artifact's role; a **home** is the place where its authoritative copy lives. They are different attributes. Architecture is a system-knowledge artifact; it usually lives in the application repository under `docs/architecture/`, but it may live in a separate architecture repository. A runbook is also system knowledge; it may live in `ops/<application>/runbooks/` rather than the application repository.

Use this reference to resolve the home before creating, moving or linking an artifact. The generic method belongs here. The actual home map belongs to the repository.

## Default homes and alternates

| Artifact | Default home | Allowed alternates |
| --- | --- | --- |
| Product brief / PRD | Product/project workspace | Application repository `docs/product/` when the team keeps product docs with code |
| Roadmap | Product/project workspace | Application repository `docs/product/roadmap.md` |
| Product feedback analysis | Engineering workspace | Application repository `docs/product/feedback/` when the team keeps durable product knowledge with code |
| Software requirements specification | Application repository `docs/requirements/srs.md` | Product documentation home |
| Test plan | Application repository `docs/testing/test-plan.md` | Engineering workspace while proposed |
| Project plan | Engineering workspace or application repository `docs/plan/` | Tracker project with milestones; tickets stay in the tracker |
| ECR | Application repository `docs/changes/` | Engineering workspace, connected document provider or Git-backed workspace, when the project's home map says so |
| Research report | Engineering workspace | Application repository `docs/research/` when the project has no engineering workspace, or when the report is durable project knowledge and that home is authorized |
| RFC | Engineering workspace | Application repository `docs/decisions/` or `docs/rfcs/` when the proposal is durable project knowledge |
| Issue | Configured tracker | Application repository `docs/issues/` when the project has no tracker; otherwise only when explicitly agreed |
| PR | Git provider | — |
| Software design description | Application repository `docs/architecture/` | Dedicated architecture repository for a multi-repo system |
| Data model | Application repository `docs/architecture/data-model.md` | Database workspace or package-local docs when the model belongs to one database or package; link it from the software design description |
| ADR / PDR | Application repository `docs/decisions/` | Engineering workspace while the decision is still proposed |
| Prototype | Application repository `prototypes/<milestone>/`, linked from the design specification | The design workspace, when the team reviews designs there |
| API specification | Contract file beside the code (`openapi/`, `asyncapi/`, schema) plus prose in `docs/api/` | Dedicated reference site generated from the contract |
| Security and privacy design | Application repository `docs/security/` | A chapter of the software design description for a small system; restricted detail in a restricted home with a pointer |
| Runbook | Operations repository `ops/<application>/runbooks/` | Application repository `docs/operations/` |
| SLO | Monitoring system or operations repository | Application repository `docs/operations/` |
| Incident record | Incident tool or operations workspace | Application repository `docs/operations/incidents/` when the project has neither |
| Release note / changelog | Git provider release or `CHANGELOG.md` | Application repository `docs/releases/` |
| README and CONTRIBUTING | Application repository root | Repo root plus component READMEs |
| Guide / tutorial | Application repository `docs/guides/` | Dedicated docs site |
| Glossary | Application repository `docs/glossary.md` | Docs site glossary |
| Code / tests / migrations | Application repository | Monorepo path or package repository |

The table gives a default, not a mandate. Preserve an established home. A second copy is not allowed to become a competing authority.

A [work record](../../system/references/work-record.md) always gets a home, because it holds where the work is. When its default home is not configured, use the repository alternate above and record the choice in the home map; the conversation is never its home. The [project record](../../system/references/project-record.md) has one fixed place.

## Resolve the home

1. **Read project instructions and the existing documentation index.** Look for `AGENTS.md`, `CLAUDE.md`, the docs index, an artifact home map, the `work records:` line of a `.conditor.md` file and explicit artifact links. That line sets the home of issue records, and of any other record it names; the [home map](#repository-artifact-home-map) holds every other home.
2. **Identify the artifact type and primary plane** using the [catalog](catalog.md) and [model](model.md).
3. **Use the established authoritative home** if one exists for that artifact and concern.
4. **If none exists**, choose the type's default home from the table above, within authorized scope. Ask before creating a new durable root, provider project or repository.
5. **Record a portable pointer** when the home is not obvious: in the repository's docs home map, for the repository and for the engineering workspace. Do not write it into `AGENTS.md`, `CLAUDE.md` or another agent instruction file. Prefer a repository-relative path or stable remote URL over a personal absolute path.
6. **Verify read/write access** and report the actual verified path, URL or revision. A tool call is not proof that the reader can open the artifact.
7. **Never create a competing authority** because another home is available or the configured one is temporarily unavailable. Report the blocker.

For coordination artifacts, [engineering workspace](storage/coordination.md) owns the storage mechanics and provider behavior. For repository artifacts, [project conventions](../../project-conventions/SKILL.md) owns the repository structure that contains them.

## Repository artifact home map

The repository should contain a small map that answers: where does each artifact type live, who owns it, and when must it change? Put the map in `docs/README.md` or `docs/artifact-homes.md` and link it from the README.

```markdown
## Artifact homes

| Artifact | Home | Authority | Owner | Update when |
| --- | --- | --- | --- | --- |
| Product brief / PRD | `docs/product/` | Canonical product intent | Product lead | Outcome, scope or priority changes |
| Product feedback analysis | `docs/product/feedback/` | Canonical product evidence for a decision | Product lead | New evidence changes scope, findings or the next decision |
| Software design description | `docs/architecture/` | Canonical implemented architecture | Architect | Boundary, interface or deployment changes |
| Data model | `docs/architecture/data-model.md` | Canonical logical data model | Data owner / architect | Entity, ownership, invariant, retention or evolution changes |
| ADRs | `docs/decisions/` | Canonical decision history | Architect / tech lead | A consequential decision is accepted or superseded |
| API reference | Generated from `openapi/`, linked from `docs/reference/` | Canonical contract | Backend lead | Contract changes |
| Runbooks | `ops/<application>/runbooks/` | Canonical operations | SRE | Failure, recovery or escalation changes |
| Guides / tutorials | `docs/guides/` | Canonical how-to | Docs owner | Workflow or command changes |
| ECR | `docs/changes/<NNNN>-<name>.md` | Canonical change record | Change owner | Each phase |
| Issue / PR | Tracker / Git provider | Views of the change | Change owner | Status or diff changes |
| Code / tests | `src/`, `tests/` | Canonical implementation | Engineering | Every change |
```

The map is an artifact with its own qualities:

- It is discoverable from the README and the docs index.
- It names the authoritative home, not every possible copy.
- It records the owner and the update trigger.
- It is updated when a new artifact type, home or owner appears, or when a home moves.
- It does not copy the artifacts themselves.

Start with the types the project actually uses. Do not create an empty folder checklist. A tiny project may need only a README, a docs index and an ADR folder.

## Update triggers

| Change | Check and update |
| --- | --- |
| User-visible behavior or scope | PRD, acceptance criteria, affected UX or journey |
| System boundary, dependency or interface | Software design description, contracts, consequential ADR |
| Persistence or ownership | Data model, generated schema or API contract, migration and recovery notes |
| Configuration or deployment | Setup commands, environment variables, runbook |
| Verification boundary | Journey coverage, known gaps, test evidence |
| Critical journey, dependency or retry behavior | SLO/indicators, telemetry gaps, alert and runbook assumptions |
| Release or incident | Release note, runbook, postmortem, follow-up decision |
| New or moved artifact home | Repository artifact home map and its README link |

## Setup and implementation

- **Setup** establishes or verifies the map. It should not invent a full documentation portfolio; it starts with the artifact types that exist.
- **Develop and implementation** read the map before creating or moving a durable artifact, resolve the intended home and authority, and update the map when a home or owner changes.
- **Release and operations** update the mapped release note, runbook, SLO or incident record.
- **Assurance** checks the map for drift, competing authorities and stale triggers.

## Local-only and published homes

A local-only artifact is not automatically a durable authority. If a revision is not published, write `repo/path@<full-sha>`, the branch and worktree, and "not published; no URL". If the artifact is published, use a resolvable link in that publication context. The [quality bar](quality-bar.md#4-resolvable-navigation) owns the link forms.

Do not migrate a configured authority because it is temporarily unavailable. Preserve the identity, report the access blocker and continue independent work. If migration is genuinely required, make it an explicit authorized decision.
