# 0001 — Conditor: simplify the collection and fit software factories

- **Status:** accepted, implementation in stages
- **Date:** 2026-12-06
- **Scope:** collection name, core plugin structure, skill set, connections, standing documents, new products, factory fit and documentation

## Context

A review of the collection and a greenfield trial found five problems.

1. **Routing and context cost.** The `sdlc` plugin has 65 skills. Guides, upstream variants and thin wrappers compete with activities for selection, and a small change can follow links across many files before work starts.
2. **Inconsistencies.**
   - `implement` has two stopping points: its catalog row and its own body disagree.
   - `develop` overlaps every phase activity.
   - `write-spec` needs `refine` to declare readiness, so one outcome takes two skills.
   - `business-strategy` competes for routing with its own activities.
3. **No defined entry for queued work.** Nothing decides whether an incoming ticket is ready, needs clarification or should be rejected before delivery starts. A software factory needs that gate.
4. **Weak support for work before the first line of code.** The artifacts center on the ECR, the record of one change. A new product first needs standing documents that describe the whole product: requirements, design, interfaces, security and privacy, a test plan and a project plan. In a greenfield trial, an agent without that guidance filed documents by topic ("permission mapping", "ontology") instead of a standard set. It produced the standard set only when asked. It could not answer "are we ready to build the first milestone?" from Conditor guidance, or break accepted documents into tickets.
5. **The name no longer fits.** "Staff" points at staff engineering. The collection covers business strategy, product management, delivery and operations.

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
5. **`artifacts` replaces `artifact-system` and the 22 `guide-*` skills.**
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
10. **`grill-me` is the only interview skill.** It is acquired upstream and kept unchanged, so it cannot gain modes. `grill-with-docs` and `to-questionnaire` are removed from the acquisition; interviewing grounded in project documents and the asynchronous questionnaire become guidance in `analyze`'s elicit mode. `grilling` stays, hidden from the slash-command list, because the upstream `grill-me` only routes to it.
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

Result: `sdlc` goes from 65 skills to 40 and `strategy` from 15 to 12. The target list is in [concepts](../concepts.md#the-core-plugins).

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
20. **Diagrams.** The existing SDLC and document diagrams stay. New diagrams are SVG, ideally generated from metadata, and are explored as alternatives before any replaces an existing one. The first set of alternatives is now generated into `docs/images/` by [the diagram builder](../../scripts/diagrams/build.py).

### Standing documents and new products

21. **Standing documents and change records are separate sets.**
    - The standing set describes the product as a whole: PRD, requirements specification, software design description, API specification, security and privacy design, test plan, UX/UI design spec, ADRs, project plan and developer guide.
    - Change records describe one change: ECR, issue, PR and release note. A change updates the standing documents it affects.
    - There are no topic documents. A new file is one of the standard types, or a section or appendix of one. The catalog carries a topic-to-document table: for example, a permission model is a section of the software design description, and an ontology is its domain model.
22. **Five new artifact types**, each with a contract, a guide and an example:
    - **Software requirements specification (`srs`)**, following ISO/IEC/IEEE 29148: testable functional and non-functional requirements with stable IDs and quality targets. An ECR points at SRS IDs instead of restating them.
    - **API specification (`api-spec`)**: prose plus the machine-readable form (OpenAPI, AsyncAPI, GraphQL SDL or an MCP schema).
    - **Security and privacy design (`security-and-privacy`)**: what the product protects, from what, and how.
      - Sections: data inventory and classification; trust boundaries and data flows; identity and permissions; threat analysis (STRIDE, with LINDDUN for privacy) with responses, assumptions and remaining risk; privacy (purpose, lawful basis, minimization, retention, consent, data subject rights); secrets; logging and detection; and the resulting requirements as SRS IDs.
      - A threat model is an analysis inside this document, not a separate type. `software-security` owns how to do the analysis.
      - A small system may keep the document as a chapter of the software design description.
      - A DPIA or other compliance judgment comes from `run-compliance-assessment` and is recorded as an assurance assessment.
    - **Test plan (`test-plan`)**, following ISO/IEC/IEEE 29119-3: test levels, evaluation sets and metrics, CI gates, and entry and exit criteria per milestone.
    - **Project plan (`project-plan`)**: milestones, work breakdown, dependencies and tickets. Each ticket points at SRS IDs, software design description sections and screens.

    The developer guide is not a new type: the README contract gains a README and CONTRIBUTING pair that may be written before code exists. The integration spec and technology constraints view proposed in planning are dropped. Integrations are a section of the software design description, and constraints are its arc42 chapter 2, with the reasons in ADRs.
23. **Standard names and structures.**
    - `architecture-set` becomes the **software design description**, structured by the arc42 chapters, with the C4, sequence, state and data-model views as its parts.
    - Each artifact reference names the standard it follows, the question it answers, the reader questions, the topics it absorbs, its default home, its status (proposed or accepted), the activity that writes it and its readiness checks.
    - The catalog gives the one-page view of the standing set.
    - Software types decide which design description sections are required, for example the domain model, permission model, AI design (prompts, evaluation, cost) and integrations.
24. **A greenfield foundation path in `system`** replaces the new-application flow of `develop`. Standing documents start as proposed and are written just in time, per milestone, rather than all up front. ECRs start with the first buildable slice.
25. **Milestones belong to `plan`.**
    - A milestone is a group of slices that delivers a demonstrable outcome. It has entry criteria (documents accepted, decisions closed, accounts and access ready) and exit criteria (acceptance, plus the test plan's gates). It is recorded in the project plan.
    - "Are we ready for this milestone?" is `plan`'s readiness check. It answers ready, ready with limits or not ready, and lists what is missing, the loose ends and a recommendation. Per-document checks come from each artifact reference.
    - `review` stays a code review activity. Documents are checked by the activity that owns them: `analyze` for requirements, `design` for design records.
    - `intake` applies the Definition of Ready to one ticket; `plan` applies entry criteria to a milestone. Both use the same outcome vocabulary.
    - Product priorities stay with product management (roadmap, `build-strategic-roadmap`). Milestone sequencing and readiness are delivery planning.
26. **`plan` breaks work down**: milestone, then slices, then tickets in the work-order shape, ready for a tracker or a factory queue. `implement` keeps preparation inside one ticket.

### Automatic use and evidence

27. **Skills are found from the situation, not only from a request.**
    - Activity and method descriptions name the conversational signals that mean they apply, such as "the discussion turns to boundaries, components or data ownership".
    - The `artifacts` description names the standard documents, so "write the requirements spec" or "we need the OpenAPI" finds it.
    - When an activity takes over, it names the focus, the document and section it writes to, and the expertise it draws on. At a phase change it suggests the next activity.
    - `setup` adds a pointer to the artifact home map and an engagement state file to the product repository's `AGENTS.md`, so a new session reads where the project stands first.
    - The trigger matrix gains multi-turn drift scenarios scored on which skills loaded and where documents were written. A client hook may remind the agent to read the engagement state; it stays optional and documented.
    - Skill selection is a model judgment. It can be measured, not guaranteed, and every implementation stage is checked against these scenarios.
28. **Greenfield eval cases**, modeled on an anonymized real project: topic documents created instead of the standard set, readiness for the first milestone, an API listed only by endpoint, ADRs left proposed, and breaking a milestone into tickets.

### Corrections and gaps carried from the review

29. **Corrections from the collection review** are fixed in the stage that touches the skill:
    - `implement` has one stopping point: a pushed change with green checks and settled review comments.
    - Scope labels (`generic`, `technical`), domains, versions and `user-invocable` match the [metadata contract](../maintainer-reference.md#metadata).
    - Stale references are removed: "development workflow", the issue-tracker path in the old `code-review` adaptation, the `coordinates` relation in the sdlc README, and missing reading paths to `system` references.
    - Eval documentation states the actual case counts and release gate.
30. **Software types live in `artifacts`**, beside the documents whose required sections they decide. `design` reads them.
31. **Everyday planning work becomes references, not skills**: backlog and prioritization, estimates and spikes, and status updates under `plan`; release notes drafted from history under `release`. `intake` covers triage.
32. **Run review is a `system` reference.** It turns a flawed or blocked agent run into a context fix, a skill change or an eval case, and gives people managing agents guidance on sampling output, limiting work in progress and owning the gates.
33. **Evidence is a stage of its own.**
    - Nightly cases install the bundles they assert on, and the trigger matrix stops revealing the expected skill through the installed set.
    - Cases run with and without Conditor as a baseline, with repeats, and run records are committed.
    - New cases cover hostile ticket text, self-certification and cost per stage, alongside decisions 27 and 28.

## Consequences

- Fewer skills compete for routing, and a small change reads fewer files before it starts.
- Renamed and removed skills break saved prompts. [Migration](../migration.md) lists every old name with its replacement, with no duplicate aliases.
- Several AGENTS.md rules change: integrating upstream content into authored skills, and guides becoming references. AGENTS.md is updated in the same change that applies them.
- The validator, the skill graph and the artifact registry change shape. Their checks move with the restructure.

## Migration map

| Old | New |
| --- | --- |
| `activity-system` | `system` |
| `artifact-system`, `guide-*` (22) | `artifacts` and its references |
| `refine`, `write-spec` | `analyze` |
| `develop` | Removed; the phase activities, plus the new-application path in `system` |
| `code-review` (upstream) | `review` |
| `grill-with-docs`, `to-questionnaire` | `grill-me`, with document-grounded and questionnaire guidance in `analyze` |
| `design-system` | `software-architecture` |
| `design-security` | `software-security` |
| `design-research` (frontend) | `ux-research` |
| `craft-competitive-analysis` | `run-market-scan` reference |
| `craft-strategy-brief` | `business-strategy` reference |
| `test-assumptions` | `validate-idea` (experiment mode) |
| `architecture-set` (artifact) | Software design description |
| `develop` new-application flow | Greenfield foundation path in `system` |
| Staff (collection name) | Conditor |

## Implementation sequence

The stages land as ordered groups of commits in one pull request. Each commit leaves the collection valid. Every stage is checked against the automatic-use scenarios in decision 27. Corrections (decision 29) land with the stage that touches each skill.

1. This record and the [concepts](../concepts.md) draft, which serves as the specification.
2. `system` and `artifacts`, with guides moved into references, the standing document set, the five new types and the greenfield foundation path (decisions 21–24).
3. Activity changes:
   - add `intake`, `analyze` and `review`
   - milestones, readiness and breakdown in `plan` (decisions 25–26)
   - planning and release references (decision 31)
   - remove `develop`
   - retire the interview variants in favour of `grill-me`
   - change the compliance kind
   - rename the two discipline methods
4. Strategy consolidation.
5. Connections: the standard composition section and its validator check.
6. Ports: schemas and `docs/factory.md`, including tickets from `plan` in the work-order shape, and the run review reference (decision 32).
7. The documentation restructure, plugin README updates, version bumps and diagram decisions. The collection name already changed in the first stage.
8. Evidence (decision 33), with the automatic-use and greenfield cases.

## Evidence

- The review findings, the software-factory research and the proposal iterations were discussed in the planning session. Their conclusions are captured above.
- **Greenfield trial (2026-12-06).** An agent helping define a new product produced PRDs, requirements, a design document and ADRs, then answered "are we ready to implement?" with: the first milestone ready, ten missing documents, open loose ends and a just-in-time recommendation. Asked for standard documents, it regrouped the topic files into ten standard types. Decisions 21–28 generalize that outcome.
- **Security and privacy sources (2026-12-07).** [NIST SP 800-218](https://nvlpubs.nist.gov/nistpubs/specialpublications/nist.sp.800-218.pdf) practice PW.1 treats threat modeling as risk modeling and asks to track security requirements, risks and design decisions together. The [W3C Threat Modeling Guide](https://www.w3.org/TR/threat-modeling-guide) feeds threat models into security and privacy considerations sections. [AEPD](https://aepd.es/media/52497) notes that a privacy threat model supports a DPIA but does not replace it. No source prescribes the sections of a security and privacy design document; decision 22 combines these sources. ISO/IEC 29134 was not checked.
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
