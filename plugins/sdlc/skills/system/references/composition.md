# Composition: select expertise without losing the outcome

This reference covers how an activity finds and uses supporting expertise: the expertise search each step runs, how skills are selected by capability, how a skill declares cross-plugin expertise, and what to do when none is installed. Read it before a step writes code or a document, or when you write a skill's `## Composition` section.

The requested activity owns its outcome, scope and stopping point. Supporting methods deepen the work; they do not replace the activity or become prerequisites. The [`artifacts`](../../artifacts/SKILL.md) skill owns artifact contracts, homes and quality.

## Search expertise per section

This is the expertise rule every activity follows before it writes code or a document. `intake` is the one exception: it classifies and routes, writes only the work record, and searches nothing. Its subjects come from two places: the **profile** of the work, which is the same for every step, and **the step's own work**, which changes from step to step. For a step that writes a document, its own work is the sections it writes, for the software types of the components in scope. The [documents by phase and software type](../../artifacts/references/catalog.md#documents-by-phase-and-software-type) table lists them: what every product needs, plus what each type adds. Each section answers a reader question, and that question is the subject to find expertise for.

Run the search as a step of the activity, before writing, and show its result, so the user can see a skipped search. Each step searches again for its own work: a skill an earlier step loaded counts only when its description covers this step's subjects.

1. **List the subjects.** Take the profile from the `Profile:` line of the [work record](work-record.md): the components and their [software types](../../artifacts/references/software-types.md), described in plain words such as "browser extension", "desktop app" or "Python CLI"; the areas the work touches, such as the interface, an API, data, infrastructure or documents; and the stack: language, framework, database, platform and build. Correct the line when the work shows more. Then add the step's own work: the sections you are about to write, or the craft the step's First item names, such as journey testing or reviewing a diff. Each subject is a phrase a skill description could contain.
2. **Search the installed skills.** Run the [skill search script](../scripts/search-skills.sh) with the subject words, such as `sh <this skill's folder>/scripts/search-skills.sh browser extension popup testing`; the session bootstrap gives its full path. It reads every installed skill's name, description and metadata, from any plugin, and ranks them by how many of the rarer words they contain. It also finds skills whose descriptions the client dropped from its list to save space. Read the descriptions it returns and pick those that cover each subject, whatever they are named and whichever package they come from. Where the script cannot run, read the descriptions of the skills the client shows in this session instead. A design-specification section on accessibility looks for interface or accessibility expertise; an SDD deployment view looks for the platform in use; a backend on a given framework looks for that framework by name. Search by the subject in plain words, not by a fixed category list. Skip skills marked for the user to start: suggest them instead of loading them.
3. **Show the result before writing.** Give a short list: each subject, the skills found for it, or "none found".

    ```text
    Expertise search: design for M1 (frontend, backend)
    - Design spec, layout and accessibility: <interface design skill>, <accessibility skill>, loaded
    - API specification: <API design skill>, loaded
    - Data model: <the database's skill>, loaded
    - Deployment view: none found; the platform's official documentation
    ```

4. **Load what applies.** Read each matching skill, check that it fits the project and the request, and carry its conclusions into the section. A skill found and not loaded needs a reason in the list.
5. **Without a matching skill, research.** Say which subjects found no installed skill. Use current primary sources: the standard, the official documentation of the technology in use, or the project's own accepted decisions. The [research](../../research/SKILL.md) method covers source quality.
6. **Record it.** Fill this step's line under `## Expertise by step` in the work record, which the step that opened the record wrote empty for each route step. Start from the line the search script printed for this step's own run: it repeats the words searched and names every skill found. Add the skills loaded, and those found but not loaded with the reason, such as `- design: searched interface, API, PostgreSQL; loaded interface-design, api-design; not loaded: postgres-performance (no query work)`. Expertise belongs to the activity, so it is recorded once, here, including the skills delegates loaded, which their returns name. An empty line, or one that reuses an earlier step's search instead of running this step's, means the step skipped the search, and the activity's completion check fails. Where the script cannot run, the line says so and names the session list it read instead. The documents the step wrote end with `## Sources` instead: what each section rests on, owned by the [quality bar](../../artifacts/references/quality-bar.md#7-sources).

Say "none found" or "none installed" only after reading this session's skill list for that subject. Skills from every installed package count, not only this one. A delegate that writes code or a document runs the same search in its own context: the brief names the subjects and the skills the coordinator found, and the delegate checks its own list as well.

Never skip a section silently. A section the activity writes from general knowledge alone still gets a row that says so, which tells the reader where to look for depth. Keep the search to this run: do not write the skills you found into `AGENTS.md`, `CLAUDE.md` or other project instruction files, because the installed set changes and the descriptions already do the selection.

Scale the search to the work, but only a light check skips it: a light check that records "no design impact" consults nothing new. Every step that runs in full searches with its own subjects, however small the change. A small change finds fewer skills that apply, and the line says why the others do not; it is never "no expertise applies" without a search. A milestone that builds a new frontend and backend searches every section the two types require.

## Search expertise per section

This is the expertise rule every activity that writes a document follows. A phase's subjects are the sections of the documents its activity writes, for the software types of the components in scope. The [documents by phase and software type](../../artifacts/references/catalog.md#documents-by-phase-and-software-type) table lists them: what every product needs, plus what each type adds. Each section answers a reader question, and that question is the subject to find expertise for.

Run the search as a step of the activity, before writing, and show its result, so the user can see a skipped search.

1. **List the subjects.** Name the sections you are about to write, for each document and each software type in scope. When the project has a stack, chosen in this work or already in the repository, add it as a subject too: its language, framework, database and platform.
2. **Search the skills this session lists.** Read the descriptions of the skills the client shows in this session, whatever they are named and whichever package they come from, and pick those whose description covers each subject. A design-specification section on accessibility looks for interface or accessibility expertise; an SDD deployment view looks for the platform in use; a backend on a given framework looks for that framework by name. Search by the subject in plain words, not by a fixed category list.
3. **Show the result before writing.** Give a short list: each subject, the skills found for it, or "none found".

    ```text
    Expertise search: design for M1 (frontend, backend)
    - Design spec, layout and accessibility: <interface design skill>, <accessibility skill>, loaded
    - API specification: <API design skill>, loaded
    - Data model: <the database's skill>, loaded
    - Deployment view: none found; the platform's official documentation
    ```

4. **Load what applies.** Read each matching skill, check that it fits the project and the request, and carry its conclusions into the section. A skill found and not loaded needs a reason in the list.
5. **Without a matching skill, research.** Use current primary sources: the standard, the official documentation of the technology in use, or the project's own accepted decisions. The [research](../../research/SKILL.md) method covers source quality.
6. **Record it.** Every document ends with `## Sources and expertise`, a table with one row per section naming the skill or source consulted, or "not applicable" and why. A one-line "expertise consulted" note is not the table. The rows include the skills delegates loaded for the work behind a section, which their returns name. The [quality bar](../../artifacts/references/quality-bar.md#7-sources-and-expertise) owns the table, and a document without it is not done: the activity's completion check fails.

Say "none found" or "none installed" only after reading this session's skill list for that subject. Skills from every installed package count, not only this one. A delegate that writes code or a document runs the same search in its own context: the brief names the subjects and the skills the coordinator found, and the delegate checks its own list as well.

Never skip a section silently. A section the activity writes from general knowledge alone still gets a row that says so, which tells the reader where to look for depth. Keep the search to this run: do not write the skills you found into `AGENTS.md`, `CLAUDE.md` or other project instruction files, because the installed set changes and the descriptions already do the selection.

Scale the search to the work. A light check that records "no design impact" consults nothing new. A milestone that builds a new frontend and backend searches every section the two types require.

## Select by capability

Use the client's observed skill inventory or supported discovery. Match the **capability described** to the need; do not maintain a hardcoded list of specialist names, plugin identifiers or filesystem paths. A description is the portable selection surface. Metadata can help where the client exposes it.

Inside a plugin, link the skill or reference at the point of use, with the reason to read it. Expertise in another plugin is described by **type and capability**, never by its skill or plugin name, so the installed description does the selection. Naming another plugin makes an optional support look like a dependency, and it is the first thing to go stale when a specialist is renamed or not installed.

## The `## Composition` section

A skill that relies on expertise from another plugin declares it in a `## Composition` section, the last section of its `SKILL.md`. The section holds only cross-plugin connections: one line per connection type, then the fallback.

| Connection type | Reaches for |
| --- | --- |
| Stack | Idioms, commands and failure modes of the affected technology |
| Discipline | Domain depth, such as interface, API, data or user research |
| Business and product | Strategy, positioning, product direction |
| Communication | Documentation, diagrams, presentations |
| Operations platform | Cloud, Kubernetes, CI/CD |
| Security and privacy | Threat, identity, supply-chain and compliance depth |

Each line reads `- **<Type>.** For <need>, use installed <capability> expertise when it is available.` The section ends with: "Without installed expertise, use project evidence and primary sources, and keep the activity's outcome, acceptance and stopping point." A method, workflow or system skill writes "the calling activity's". The repository validator checks the labels, the wording, the fallback and that a skill relying on installed expertise has the section.

## Typical needs and the expertise to seek

| Need encountered during work | Expertise to seek | Fit to establish |
| --- | --- | --- |
| Product outcome, priority or useful slice is unclear | User-problem discovery, prioritization and evidence synthesis | Actual audience, supplied evidence and requested stopping point |
| Service behavior changes | Authority, transactions, stored state, failure and consumer contracts | Accepted implementation and affected boundaries |
| A meaningful interface change | Interaction design, visual hierarchy, accessibility and task language | Actual platform, components, users and affected states |
| An accepted backend needs implementation | Language/framework/persistence expertise | Repository evidence, actual versions and existing commands |
| Delivery infrastructure changes | Artifact identity, trust, compatibility and recovery, then provider implementation | Chosen CI, artifact ecosystem, destination and authorization |
| Documentation or architecture explanation | Writing craft and architecture subject expertise | Actual reader, current evidence and accepted decisions |

Read the matching guidance when available, check its fit and carry useful conclusions into the work. A specialist can also be requested directly; selecting a discipline does not start a full lifecycle.

## Compose domain, interface and technical guidance

A substantive interface task can need three kinds of judgment concurrently:

- **Application/domain or archetype expertise** defines objects, workflows, data meaning and candidate patterns.
- **General interface design** synthesizes information architecture, interactions, visual direction and critique.
- **Technical/platform expertise** contributes existing component contracts, system constraints and implementation feasibility.

These are responsibilities, not an invocation chain. A domain specialist can design without the generic skill; generic design can work without a matching archetype; later verification can send an assumption back for revision. Reconcile conflicts against accepted product outcomes, domain/authority invariants, accessibility/platform obligations and observed evidence.

## Fallback when expertise is absent

| Situation | How work proceeds |
| --- | --- |
| A relevant specialist is available | Read it, confirm applicability and incorporate its guidance within the current scope |
| No specialist, but the project establishes an approach | Use authoritative instructions, code/configuration, accepted decisions and the existing toolchain |
| No specialist or established approach | Use general expertise and current primary sources; verify against the same acceptance criteria |
| A material decision remains unresolved | Investigate technical facts, ask only for the actual unresolved choice and continue independent work |
| A required tool, access or execution target is unavailable | Complete useful independent work and report the precise boundary |

Missing guidance is not missing capability. A Python change can proceed without a Python skill; native operation cannot be claimed without the required runtime/device evidence. Do not install guidance automatically, replace an accepted technology, bypass native controls, start another explicit-only activity or ask again for authority already granted.

## When guidance conflicts with the project or environment

Optional guidance is not authority over the accepted project. Apply these rules:

- **Project constraints win.** An accepted project convention, explicit task constraint or requested outcome overrides an optional method's defaults. A stdlib-only task does not become a framework project because a stack guide prefers one.
- **A task-specified interface is a user decision.** When no user is available and the task names the public interface, seam, file home or command surface, treat that as the agreed decision rather than asking again.
- **Unavailable surfaces do not erase the method.** If a method assumes slash commands, a Git flow, parallel subagents or a tool that is not present, apply its intent inline, record the adaptation and keep the same acceptance standard.
- **Do not treat upstream defaults as authority.** Upstream methods are inputs, not project policy. Preserve their useful reasoning and drop assumptions that conflict with the accepted environment.
- **Record the deviation.** A skipped step, adapted command or unavailable check belongs in the evidence record, not in silent success.

## Keep the activity in charge

- The activity chooses enough expertise to answer the actual question. Reuse accepted solutions for small corrections.
- Descriptions advertise applicability, not absolute precedence. Do not turn an optional specialist into a routing dependency.
- Preserve required internal links and package resources. Optional cross-package guidance is selected by capability, not by a resolver.
- Keep reference atlases, pattern libraries and blueprints separate from execution tasks; do not copy their whole contents into a generic skill.
- Respect native invocation controls and the requested stopping point. Help may name observed activities; it must not fire them.
