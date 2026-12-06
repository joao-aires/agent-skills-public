# 0001 — Conditor: simplify the collection and fit software factories

- **Status:** accepted, implementation in stages
- **Date:** 2026-12-06
- **Scope:** collection name, core plugin structure, skill set, connections, factory fit and documentation

## Context

A review of the collection found four problems.

1. **Routing and context cost.** The `sdlc` plugin has 65 skills. Guides, upstream variants and thin wrappers compete with activities for selection, and a small change can follow links across many files before work starts.
2. **Inconsistencies.**
   - `implement` has two stopping points: its catalog row and its own body disagree.
   - `develop` overlaps every phase activity.
   - `write-spec` needs `refine` to declare readiness, so one outcome takes two skills.
   - `business-strategy` competes for routing with its own activities.
3. **No defined entry for queued work.** Nothing decides whether an incoming ticket is ready, needs clarification or should be rejected before delivery starts. A software factory needs that gate.
4. **The name no longer fits.** "Staff" points at staff engineering. The collection covers business strategy, product management, delivery and operations.

The goal is a collection that people can use directly and that fits any software factory, without depending on a specific factory product.

## Decisions

### Name and packaging

1. **The collection is named Conditor** (Latin: founder, builder). The repository and marketplace carry the name. Plugins keep descriptive names, so installs read `sdlc@conditor` and `strategy@conditor`. The name screen is recorded under [Evidence](#evidence). The documentation adopts the name first. Renaming the published marketplace, and the install commands with it, waits for the repository and organization identifiers. Visual identity work (logo, mascot, imagery) is on hold; when it resumes, a less cartoonish take on the "kitchen map" direction, which maps a pâtisserie's stations to the lifecycle, is the starting point.
2. **One repository, two lines that can be split later.**
   - **Core line:** `sdlc`, `strategy`, `documentation`, `visualization` and the stack-neutral discipline packs.
   - **Stacks line:** the technical packs.
   - Core never names a stacks skill; it reaches stacks only by capability. Each line can be catalogued and built on its own.
3. **Strategy stays a separate plugin.** Founders and delivery teams are different audiences, and `/sdlc:raise-capital` would read wrong. `business-strategy` becomes the plugin's shared reasoning model: a short description, model invocation turned off, and the triggers carried by its activities.

### Core skill structure

4. **`system` replaces `activity-system`.** It owns how work moves: invariants, authority, connections, transitions, engagement state, delegation, dispatch, phase handoff, implementation preparation, minimal change, project fit and the factory ports.
5. **`artifacts` replaces `artifact-system` and the 23 `guide-*` skills.**
   - Each artifact type gets one reference that holds its contract, guide and example.
   - The skill description names every artifact type it covers.
   - It also owns the artifact model, homes and storage, the quality bar, assurance and the registry.
6. **`intake` is a new activity.** It sits between product management and delivery. It classifies a request or ticket, removes duplicates, checks fit with product direction, applies the Definition of Ready, shapes the ticket's requirements and assigns a risk tier (R0–R3). It ends at one of five outcomes: `ready`, `needs-clarification`, `escalate-to-product`, `deferred` or `rejected` with a reason.
7. **`refine` is renamed `analyze`.** It covers requirements analysis, not ticket grooming. `write-spec` folds into it:
   - **Elicit mode:** for uncertain needs, using `requirements-engineering`.
   - **Synthesize mode:** turns an existing conversation or decision into requirements, using the synthesis checklist from `write-spec`.
   - A conversation that settled a technical design becomes a design record through `design`'s Decide mode.
   - ID and acceptance rules move to the ECR reference in `artifacts`.
8. **`develop` is removed.** The phase activities are well defined, so people move through them directly. The new-application path becomes a documented path in `system`.
9. **`review` is a new authored activity.** It takes the value of the upstream `code-review` and has its own stopping point at findings. Review is not testing.
10. **`grill-me` is the only interview skill.** `grilling`, `grill-with-docs` and `to-questionnaire` become its modes: grounded in docs, or as an async questionnaire.
11. **`run-compliance-assessment` becomes an activity.** It is requested directly, produces the assurance assessment and has its own stopping point.
12. **Methods use discipline names; activities use verbs.**
    - `design-system` becomes `software-architecture`, and `design-security` becomes `software-security`.
    - In the frontend plugin, `design-research` becomes `ux-research`.
    - Stack methods keep the `<area>-design` pattern.
13. **Operations activities stay separate.** Skills are not merged just to match an SDLC phase. `implement` and `fix` stay distinct, and so do the operations activities. A skill may still name its phase in metadata.
14. **Upstream skills** stay as plugin-level skills when they work directly: `tdd`, `diagnosing-bugs` and `codebase-design`. When they don't, their content is integrated into the authored skill that owns the outcome, with attribution kept in the notices. Agent Depot is used only where it adds value.
15. **Strategy goes from 15 skills to 12.**
    - `craft-competitive-analysis` becomes a reference of `run-market-scan`.
    - `craft-strategy-brief` becomes a reference of `business-strategy`.
    - `test-assumptions` merges into `validate-idea`, which gets two modes: triage and experiment.

Result: `sdlc` goes from 65 skills to 39 and `strategy` from 15 to 12. The target list is in [concepts](../concepts.md#the-core-plugins).

### Connections and descriptions

16. **Connections follow one pattern:**
    - Same-plugin links stay inline at the point of use, with a reason to read them.
    - `## Composition` holds only cross-plugin connections. It uses fixed wording per connection type (stack, discipline, business/product, communication, operations platform, security/privacy) and states the fallback.
    - Handoffs stay in the phase handoff matrix. A skill notes a handoff inline only when it is unusual.
    - The validator checks that a skill relying on outside expertise has the section.
17. **Descriptions follow a predictable pattern by kind.** Each says what the skill provides, framed by its kind, with no exclusion lists. There is no CI word-budget check.

### Factory fit

18. **Conditor defines contracts; host software runs them.** The ports are:
    - work order and return record
    - evidence block and decision request
    - the intake and stage outcome vocabularies
    - risk tiers
    - a list of host requirements: queue and lease, isolated workspace, scoped credentials, an independent reviewer runtime, approval pinned to the commit, and telemetry

    The ports become schemas, and the prose is derived from them. There is no factory profile specific to GitHub or any other host.

### Documentation

19. **Each concept has exactly one owner page.** The docs serve four reader needs: understand, apply, judge and extend.
    - [`docs/concepts.md`](../concepts.md) owns the model that applies across the repository.
    - Plugin READMEs keep the template and describe only their own model.
    - Inventories are generated.
    - `docs/factory.md` covers factory use.
20. **Diagrams.** The existing SDLC and document diagrams stay. New diagrams are SVG, ideally generated from metadata, and are explored as alternatives before any replaces an existing one. The first set of alternatives is in [exploratory diagrams](../images/explore/README.md).

## Consequences

- Fewer skills compete for routing, and a small change reads fewer files before it starts.
- Renamed and removed skills break saved prompts. [Migration](../migration.md) lists every old name with its replacement, with no duplicate aliases.
- Several AGENTS.md rules change: integrating upstream content into authored skills, and guides becoming references. AGENTS.md is updated in the same change that applies them.
- The validator, the skill graph and the artifact registry change shape. Their checks move with the restructure.

## Migration map

| Old | New |
| --- | --- |
| `activity-system` | `system` |
| `artifact-system`, `guide-*` (23) | `artifacts` and its references |
| `refine`, `write-spec` | `analyze` |
| `develop` | Removed; the phase activities, plus the new-application path in `system` |
| `code-review` (upstream) | `review` |
| `grilling`, `grill-with-docs`, `to-questionnaire` | `grill-me` modes |
| `design-system` | `software-architecture` |
| `design-security` | `software-security` |
| `design-research` (frontend) | `ux-research` |
| `craft-competitive-analysis` | `run-market-scan` reference |
| `craft-strategy-brief` | `business-strategy` reference |
| `test-assumptions` | `validate-idea` (experiment mode) |
| Staff (collection name) | Conditor |

## Implementation sequence

Each step is its own pull request and leaves the collection valid.

1. This record and the [concepts](../concepts.md) draft, which serves as the specification.
2. `system` and `artifacts`, with guides moved into references.
3. Activity changes:
   - add `intake`, `analyze` and `review`
   - remove `develop`
   - merge the `grill-me` variants
   - change the compliance kind
   - rename the two discipline methods
4. Strategy consolidation.
5. Connections: the standard composition section and its validator check.
6. Ports: schemas and `docs/factory.md`.
7. The Conditor rename, the documentation restructure and diagram decisions.

## Evidence

- The review findings, the software-factory research and the proposal iterations were discussed in the planning session. Their conclusions are captured above.
- **Name screen (2026-12-06, preliminary, not trademark clearance).** Overall risk is medium; proceed, subject to the conditions below.
  - **Prior users:**
    - A French public research-publication index uses the name (CNRS/Inist, `conditor-project` on GitHub, dormant since 2023).
    - A small Dutch web-development and hosting business uses it (`conditor.ai`, `getconditor.com`).
    - A US mark CONDITOR (serial 98377203) is active. Its primary class appears to be outside software, but the goods list was not read.
    - No agent, skill or developer-methodology product with the name was found.
  - **Identifiers:**
    - Taken: the GitHub user `conditor`, the Docker Hub org `conditor`, PyPI `conditor` (an abandoned placeholder), and `conditor.com`, `.ai`, `.org` and `.dev`.
    - Free: npm `conditor`, crates.io `conditor`, the GitHub logins `conditor-dev`, `conditorhq` and `getconditor`, and probably `conditor.io`, `.sh` and `.app`.
  - **Language:**
    - The Latin meaning fits.
    - "Konditor" means confectioner in German and the Scandinavian languages.
    - The name is easily misheard as "Conductor", a crowded name among agent tools.
  - **Conditions before commercial use:**
    - A professional trademark search in the US, EU, UK and WIPO for classes 9, 35, 41 and 42.
    - A review of the US mark and of the Dutch business's prior rights.
    - Securing a GitHub org such as `conditor-dev` and a domain early.
  - The marketplace name `conditor` is not globally registered, so installs can still read `sdlc@conditor`.
