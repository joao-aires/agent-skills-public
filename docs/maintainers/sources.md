# Sources and compatibility

[Maintainer guide](../maintainer-reference.md) · [Catalogue](#upstream-catalogue) · [Adaptations](#adaptations) · [Matt selection](#matt-pocock-selection) · [Application references](#application-references) · [Capability architecture](#product-and-capability-architecture) · [Documentation methods](#documentation-methods) · [Plugin ownership](#plugin-ownership)

## Upstream catalogue

For authoring principles and rule ownership, see [keeping guidance focused](../maintainer-reference.md#keep-guidance-focused).

The [manifest](../../agent-depot.json) declares repositories, accepted artifact commits, destinations and consumer packaging metadata within each artifact. The [Depot lockfile](../../agent-depot.lock.json) records file integrity and provenance. Checkouts contain complete, unmodified acquired skills in their plugin folders. Build bundles to apply the collection’s adaptations and generate notices before loading them in a client. I select sources for provenance, maintenance, licensing and fit with these workflows. Popularity is supporting evidence, not proof of correctness.

| Plugin | Source | Selected skills |
| --- | --- | --- |
| ai-adk-development | [google/adk-python](https://github.com/google/adk-python) | adk-agent-builder, adk-architecture, adk-debug, adk-git, adk-review, adk-sample-creator, adk-setup, adk-style, adk-unit-design, adk-unit-guide, adk-verify-snippets |
| ai-langchain-development | [langchain-ai/langchain-skills](https://github.com/langchain-ai/langchain-skills) | langchain-fundamentals, langgraph-fundamentals, langgraph-persistence, langchain-dependencies |
| ai-python-development | [anthropics/skills](https://github.com/anthropics/skills) | mcp-builder |
| backend-python-development | [trailofbits/skills](https://github.com/trailofbits/skills) | modern-python |
| sdlc | [mattpocock/skills](https://github.com/mattpocock/skills) | codebase-design, diagnosing-bugs, tdd, grill-me, grilling |
| documentation | [mattpocock/skills](https://github.com/mattpocock/skills) | handoff, writing-for-agents |
| development-tooling | [github/awesome-copilot](https://github.com/github/awesome-copilot) | github-actions-hardening |
| development-tooling | [microsoft/playwright-cli](https://github.com/microsoft/playwright-cli) | playwright-cli |
| development-tooling | [trailofbits/skills](https://github.com/trailofbits/skills) | supply-chain-risk-auditor |
| documentation | [blader/humanizer](https://github.com/blader/humanizer) | humanizer |
| frontend-development | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | impeccable |
| frontend-development | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | ui-ux-pro-max |
| frontend-reactjs-development | [shadcn-ui/ui](https://github.com/shadcn-ui/ui) | shadcn |
| frontend-reactjs-development | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | vercel-composition-patterns, vercel-react-best-practices |
| frontend-reactjs-development | [wshobson/agents](https://github.com/wshobson/agents) | tailwind-design-system |
| operations-platforms | [Azure/AKS-Skills](https://github.com/Azure/AKS-Skills) | aks-cost-optimization |

## Adaptations

| Area | Packaged behavior or limitation |
| --- | --- |
| Frontend and Python | Pointers to local conventions; accepted project choices take precedence. Tailwind v4 is the new-project default; existing versions need no automatic migration. shadcn guidance applies to compatible installed primitives. |
| MCP and AI | Local framing prefers Python/standalone FastMCP for new servers and distinguishes it from MCP SDK examples. Existing choices remain authoritative; MCP-only work needs no LLM evaluation. |
| Matt workflows | Preserve dependency groups, resources and native controls. The elicitation reference of `analyze` rewrites the upstream interview and questionnaire guidance with attribution; only `grill-me` and `grilling` are still acquired. Add [system](../../plugins/sdlc/skills/system/SKILL.md); tickets remain optional and setup is explicit. Map `docs/agents/` to `documentation/engineering/` and `docs/adr/` to `documentation/decisions/adr/`, respecting existing paths. |
| Targeted Matt changes | The setup-prerequisite rewrite went with the retired acquisitions; give the implementation workflow a tracker-neutral description. The upstream implementation entry point is retired from acquisition; a source link is recorded in the plugin README and its body is not packaged. |
| Review and supply chain | The security-diff method uses its included procedure without an unavailable registered agent. The pinned supply-chain parser does not cover pnpm/yarn; missing coverage is not a clean audit. |
| AKS cost | Azure AKS only, with its six references. Other platforms use contextual first-party guidance. |
| Strategy knowledge | The `strategy` package's [reviewed sources](../../plugins/strategy/references/sources.md) records ten public strategy and startup repositories read at pinned revisions. Nothing was acquired: every reference and asset is original local synthesis, and no upstream skill, template or asset filename is redistributed. |
| Property-based testing | Localized from the Trail of Bits property-based testing skill (CC-BY-SA-4.0, `82fe822`) into `test/references/property-based.md`; the guidance is rewritten and no upstream files are packaged. |
| Repository instructions | The repository-instruction acquisition was retired and its source directory removed; the local method absorbs the approach, and local framing treats size/format targets as heuristics, sample commands/attribution as examples and host instruction precedence as authoritative. |
| Nested plugin manifests | The Humanizer repository ships its own `.claude-plugin/` (plugin and marketplace manifests) inside the skill. The `nested-plugin-manifests` adaptation leaves that directory out of the built skill, because claude.ai skips a plugin with a nested `.claude-plugin/plugin.json`; the committed snapshot keeps it. The built-output check rejects any nested `.claude-plugin`. |
| Visibility and labels | Preserve explicit upstream controls; set support visibility only when absent. Scope/stack/role/invocation labels describe use, not permissions. |

Agent Depot acquires accepted artifact commits and records file identities without executing upstream scripts. Built `UPSTREAM.json`, `UPSTREAM-NOTICES.json` and license files record provenance. Trail of Bits material is CC-BY-SA-4.0; other acquired sources are MIT or Apache-2.0 as recorded at their pins. Bundles have mixed-license notices. Embedded live links/commands can still change despite source pinning. Private installed content is never redistributed.

## Bundled interface methods

`frontend-development` includes Impeccable at `c3bb418ee38ee49a6b999b7752c1368f3123a2bd` (packaged skill version 4.8.0) and UI/UX Pro Max at `b7d5353e0130feb8c5574ef1251f8a1db1873ccb`. Both are accepted fixed commits, without floating tracking. Agent Depot acquired the complete selected skill roots and external legal files through a reviewed plan. Impeccable's plugin agent prompt directory is also mapped into its skill's `agents/` resources; clients do not automatically register these prompts. Original snapshot bytes remain unchanged. Generated output adds only usage labels and support visibility when the native control is absent. Impeccable's explicit user invocation remains intact.

Impeccable is Apache-2.0 with its original `UPSTREAM-LICENSE.txt` and `UPSTREAM-NOTICE.md` (including the upstream platform-reference attribution); UI/UX Pro Max is MIT with its copyright/license retained. The frontend root MIT license covers authored files; the builder marks the distributed bundle mixed-license and generates per-skill notices. No upstream application implementation or paid visual assets are copied.

[interface-design](../../plugins/frontend-development/skills/interface-design/SKILL.md) owns proportional discovery, feedback and the shared brief; it conditionally loads these bundled methods rather than duplicating their style catalogues or critique playbooks. Direct invocation remains supported. Native runtime discovery and adherence require client trials; links are not an invocation engine. The [bundled-method reference](../../plugins/frontend-development/skills/interface-design/references/bundled-design-methods.md) explains installed paths and authority boundaries.

Pro Max's Python search/data runs locally. Its client-specific source examples are resolved against the actual installed skill directory without rewriting upstream prose. Impeccable's launcher pins an engine version/checksums but the platform binary is not vendored; first execution can download it, and operator overrides are possible. The plugin does not install its hooks, register agents or activate live/generation services. Its documented launcher-unavailable fallback remains available. Offline build/snapshot verification therefore differs from complete engine/runtime validation. Review launcher, native controls, external service assumptions and checksum changes during updates. Preserve full resource groups and use the existing [maintenance procedure](../maintainer-reference.md#upstream-snapshots), then check effective output and bundled search execution outside the repository.

The original [creative implementation reference](../../plugins/frontend-development/skills/interface-design/references/creative-implementation.md) explains mechanism selection, periodic image rings, shader displacement, motion lifecycle and export. AlignCanvas is a quality reference, not a source-code dependency or a verified private stack; linked component libraries remain reference-only. The [creative UI acceptance protocol](../../plugins/frontend-development/creative-interface.md) defines behavioral comparisons and evidence limits.

## Matt Pocock selection

The selection below reviews 27 upstream skills at [the pinned revision](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d). The current build retains 7: five in `sdlc`, with `handoff` and `writing-for-agents` in `documentation`. Six are integrated into local owners, four are replaced by local methods, and one is retired. Exclusions keep the bundle focused; they do not judge upstream quality.

| Skill | Decision | Reason or constraint |
| --- | --- | --- |
| ask-matt | Remove | Routes only Matt's catalogue and assumes his full flow; the plugin usage guide covers the wider collection. |
| setup-matt-pocock-skills | Remove | Configures trackers, labels and domain files, not plugin installation. Project conventions already cover relevant setup. |
| triage | Remove | Depends on a tracker state machine and labels; outside this bundle's default workflow. |
| to-tickets | Remove | Publishes a tracker-specific task graph; local specs/plans provide scope without tickets. |
| wayfinder | Remove | Requires a map of decision tickets and a large tracker workflow. |
| teach | Remove | Turns the application directory into a separate learning workspace with lessons, resources and learning records. |
| wait-what | Remove | A conversational clarification shortcut; ordinary instructions can request a clearer explanation. |
| wizard | Remove | Generates a scripted human provisioning procedure; adds machinery beyond the default contribution workflow. |
| pr | Remove | Its mandatory visual/evidence/merge-danger template overlaps and conflicts with the concise local contribution guide. |
| grill-me | Keep | The one interview skill: explicit, without persistent domain docs; calls grilling. |
| Document-grounded interview | Integrate into `analyze` elicit mode | Interviewing grounded in project documents becomes guidance in the elicitation reference, with answers recorded in the SRS, ECR or glossary. Acquisition removed in the Conditor restructure (`sdlc` 2.0.0). |
| grilling | Keep | The target `grill-me` calls; a shared interview primitive used only within requested clarification. Kept so the unchanged `grill-me` still resolves. |
| domain-modeling | Replace with local method | Keeps terminology discipline but follows local glossary and ADR homes/formats. |
| Asynchronous questionnaire | Integrate into `analyze` elicit mode | The asynchronous questionnaire becomes guidance in the elicitation reference; writing it does not authorize sending it. Acquisition removed in the Conditor restructure (`sdlc` 2.0.0). |
| Spec synthesis | Integrate into `analyze` synthesize mode | Synthesis remains useful; tracker publication and the exhaustive story catalogue do not fit. |
| implement | Retire acquired entry | Replaced by a local SDLC implementation activity; source link recorded in the plugin README, no copied body. |
| Dependency-ordered implementation | Integrate into `implement` | Parallel-increment ordering becomes an optional mode; no tracker or second activity. |
| tdd | Keep | Behavior-focused testing; apply proportionately at established test boundaries. |
| Two-axis code review | Integrate into `review` | The standards and spec axes and the smell baseline become the local `review` activity, with attribution in its smell-baseline reference. Acquisition and its tracker rewrite removed in the Conditor restructure (`sdlc` 2.0.0). |
| diagnosing-bugs | Keep | Reproduction, hypothesis tests, regression evidence and cleanup. |
| research | Replace with local method | Speaks the research-report artifact language and resolves its home. |
| prototype | Replace with local method | A specified prototype, built inside `design` from the journeys and design documents on a design system built first, plus short logic and layout probes; interface design and UX writing expertise comes from the expertise search. |
| codebase-design | Keep | Module/interface design technique; project vocabulary takes precedence over its terminology preferences. |
| Architecture scan | Integrate into `run-quality-review` | The scan becomes an optional reference; no HTML/CDN/interview requirement. |
| retro | Replace with local method | Keeps session learning but drops foreign repository and reviewer-agent assumptions. |
| handoff | Move to `documentation` | It is a reader-facing context note, not an SDLC activity. |
| writing-for-agents | Keep, move to `documentation` | Instruction structure, pointers and progressive disclosure; complements Humanizer's prose editing and belongs with documentation craft. |

## Application references

The review on 2026-10-11 covered manifests, official template code and published guidance, not complete architecture audits. No application code, assets or unlicensed skill content was copied. Reviewed source revisions and compatibility limits are recorded below.

| Source | Reviewed revision | Evidence and limits |
| --- | --- | --- |
| [Dub](https://github.com/dubinc/dub) | `bc7eeb882ead4652ed375545db81bb79b72137e8` | Next.js/React, Tailwind v3, Radix, table/form primitives. Evidence that mature applications need not migrate to v4 to follow coherent conventions. |
| [Cal.diy](https://github.com/calcom/cal.diy) (~48.9k stars; redirect from cal.com) | `54343aa685ae8f33159d2f485ec4a57bad5c574a` | Next.js, Tailwind v4 and reusable UI packages. Reference only; do not transplant scheduling-specific architecture. |
| [Supabase Studio](https://github.com/supabase/supabase/tree/master/apps/studio) | `8617532ae1a41571d5d557cd24c6f5f2565d9230` | Tailwind/Radix, tables/forms and multiple framework paths. Repository adoption does not measure Studio usage; not a prescription for its backend scale. |
| [FastAPI full-stack template](https://github.com/fastapi/full-stack-fastapi-template) | `7257e606cb94eada1dca40173e2b7f99dd549bc6` | First-party auth, sessions and full-stack integration. Uses SQLModel and Vite; my SQLAlchemy/Next.js defaults remain explicit. |
| [FastAPI best practices](https://github.com/zhanymkanov/fastapi-best-practices) | `5e00aa6095521f0d00e4eec2ef0afa44cd566af4` | Domain organization, blocking/async distinctions and production cautions. Community reference, not a package; no redistribution license assumed. |

Implementation details and exceptions live beside [frontend conventions](../../plugins/frontend-reactjs-development/skills/frontend-conventions/references/sources-and-exceptions.md) and [backend conventions](../../plugins/backend-python-development/skills/backend-conventions/references/sources-and-exceptions.md). First-party stack documentation supplies backend details; no unified official FastAPI/SQLAlchemy/Alembic skill is claimed. The target of avoiding reference lookup in 90 to 95% of routine uses remains unmeasured.

## Reference-only and excluded sources

| Source | Decision |
| --- | --- |
| [Vercel web-design-guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) | Reference only: no declared redistribution license at review and a floating guideline fetch. |
| [Amplitude analyze-feedback](https://github.com/amplitude/builder-skills/tree/51838c2d85560466d1bbc174ea0e645bb9c44ea9/analytics-skills/skills/analyze-feedback) | Reference only: Amplitude MCP dependency and no explicit redistribution license at the reviewed pin. No MCP is configured; the local feedback skill works with existing evidence. |
| Jezweb tailwind-v4-shadcn | Not acquired: directory absent at reviewed repository HEAD `1260fa7439b36b18dbf16648ccc7fb44783f6c23`; published setup was Vite-specific. |

Optional [shadcn MCP](https://ui.shadcn.com/docs/mcp) and [Playwright MCP](https://github.com/microsoft/playwright-mcp) require client setup. Hooks use [client extensions](https://agent-plugins.org/specification#8-client-extensions), not a portable hooks field. SigNoz is a replaceable local OTel preference; its [community support is best-effort](https://signoz.io/support/). Provider versions, resources and edition limits require contextual checks; operating/security guidance does not establish compliance.

## Repository-instruction and visual-craft selection

[Sentry repository-instruction method](https://github.com/getsentry/skills/tree/f57ada2d0b640406ea7e25b11d636c530e77c58b/skills/agents-md) was reviewed and integrated into the local [repository-instruction maintenance method](../../plugins/sdlc/skills/project-conventions/references/repository-instructions.md). Its inspect-first method, exact command/path checks, compact tables and anti-pattern list are retained as local guidance. The acquisition is retired; the upstream line targets, sample package manager and attribution blocks remain examples, not project policy. GitHub's create-agentsmd was also reviewed; its comprehensive section/template approach adds less to this collection's concise, conditional guidance.

The previous Anthropic [frontend-design](https://github.com/anthropics/skills/tree/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/frontend-design) snapshot (Apache-2.0) has been retired from the packaged catalogue to avoid a competing generic UI entry point. Its useful creative-direction, typography and critique ideas were re-expressed as original guidance in [interface design](../../plugins/frontend-development/skills/interface-design/SKILL.md) and [visual craft](../../plugins/frontend-development/skills/interface-design/references/visual-craft.md), without redistributing the upstream instruction text or assets. The external pinned source remains a provenance and quality-comparison reference, not an acquired package. Domain specialists contribute semantics and archetype decisions, general interface design reconciles IA, interactions and visual craft, and technical specialists shape feasible design and implement accepted choices.

The original [frontend-design](https://www.skills.sh/anthropics/skills/frontend-design) remains a comparator for future creative-quality trials. Popularity does not establish that an integrated method matches upstream quality; behavioral comparisons remain necessary.

## AI development, testing and operations segmentation

The generic ai-development package contains four independently useful disciplines. Ai-development owns application patterns, architecture tradeoffs, model/context/tool choices, skills/harness integration and protocols. Ai-testing owns conceptual evaluation levels, cases, measures, acceptance and regression evidence. Ai-evaluation owns the program-level evaluation lifecycle, dataset and slice governance, baselines, gates, production sampling, red-team coverage and reporting. Ai-operations owns AI-specific task and quality signals, provider/resource limits, cost, drift, configuration changes and recovery. Development keeps concise pointers to those owners; it no longer duplicates detailed evaluation or operating methods. None requires an evaluator SDK, instrumentation library or vendor.

Ai-deepeval-testing owns the selected Python/DeepEval test-case, dataset, metric and script/pytest-style CI integration. Python-ai-observability owns Python OpenTelemetry provider/instrumentor/exporter integration, context propagation, privacy controls and received-signal verification. AI-conventions retains provider and FastMCP implementation. These three local technical skills share ai-python-development with the acquired mcp-builder, for four skills in total. A Python evaluation runner need not imply a Python application. Generic service reliability and incident procedures remain with relevant operating expertise, and Collector/backend deployment remains with matching platform/tool guidance. Optional specialists are selected by capability; missing expertise does not remove essential reasoning or lower acceptance.

The [DeepEval evaluation guide](https://deepeval.com/docs/evaluation-introduction), [metrics](https://deepeval.com/docs/metrics-introduction) and [CI instructions](https://deepeval.com/docs/evaluation-unit-testing-in-ci-cd) informed the original testing skill. The official [DeepEval skills](https://github.com/confident-ai/deepeval/tree/main/skills) were reviewed but not acquired: their mandatory intake/synthetic-data generation, hosted-service preference and fixed iteration defaults do not fit this collection's scope and composition principles. API documentation remains the implementation authority; no hosted account or generation loop is imposed.

The Python observability skill uses [Python instrumentation](https://opentelemetry.io/docs/languages/python/instrumentation/), [exporters](https://opentelemetry.io/docs/languages/python/exporters/) and the selected [GenAI conventions](https://opentelemetry.io/docs/specs/semconv/gen-ai/). These are technical integration choices, not a generic monitoring-vendor preference. Traces describe execution; evaluations assess quality, even when a platform offers both. No SDK/backend or live evaluation was installed or exercised for this guidance change.

## Capability expansion sources

The Phase 1 and application-type additions are original local methods; no new upstream skill was acquired for them. Their primary references are recorded with each skill and reference:

- `ux-research` uses the official [Mobbin](https://mobbin.com/mcp) and [Refero](https://refero.design/mcp) MCP documentation for optional access, plus NN/g guidance for the boundary between competitive review and user research. Neither paid service is required.
- `ai-evaluation` and the DeepEval references use DeepEval's evaluation, dataset, metric, CI and local-storage documentation, the official DeepEval skills as reviewed comparators, and OpenAI and Anthropic evaluation guidance. The hosted-service and synthetic-generation defaults are not adopted.
- `rest-api-design` and `graphql-design` use the HTTP RFCs, OpenAPI 3.1, the GraphQL specification and Relay/Apollo guidance. Draft headers are labelled as drafts, and Microsoft's older general REST guide is not treated as current.
- `event-driven-design` and `distributed-systems` use Kafka and Schema Registry documentation, AsyncAPI, CloudEvents, outbox/idempotency material, Google SRE and AWS reliability guidance, and Jepsen/Raft/time sources for guarantee limits.
- `cli-development` uses the Command Line Interface Guidelines, POSIX utility and exit-status conventions, GNU conventions, 12-factor CLI guidance, XDG and language packaging references.
- The CI/CD references use GitHub Actions documentation, actionlint, zizmor and a primary continuous-integration source.
- `business-strategy` option work uses Porter, Lafley/Martin and Rumelt as strategy references; the local matrix and evidence rules are original.

These sources inform the methods. They do not establish that a particular project has satisfied them, and no source text is copied.

## Operations and visualization provenance

The supplied portable operations guidance is local material under this repository's license. Private source-note companions, inventories, incident identities, internal skills, factory runtime and fixed schedules are excluded. Public primary references remain with the skills.

| Current package | Material |
| --- | --- |
| sdlc | Full lifecycle: development, delivery, operations, security and governance |
| backend-python-development | Python automation engineering |
| operations-platforms | JVM, Kubernetes and AKS expertise |
| development-tooling | Selected implementation tools |
| visualization | The supplied system-flow-explorer with its renderer, validator, examples and checks; diagram and presentation resources |

Platform boundaries and native invocation controls remain explicit. Numerical examples are contextual. The [reference](../reference.md) lists phases and activities.

## System and client design choices

I retain the pinned Matt codebase-design and domain-modeling techniques for interfaces and domain concepts. I reviewed [wshobson architecture-patterns](https://github.com/wshobson/agents/blob/main/plugins/backend-development/skills/architecture-patterns/SKILL.md), a widely installed backend-pattern skill, but keep it reference-only: its prescribed Clean/Hexagonal/DDD structures are narrower than product-led system decisions. My local software-architecture skill coordinates outcomes, alternatives, boundaries, operating constraints and delivery across new products and feature changes; it does not copy the upstream body or change existing source pins.

My desktop default is TypeScript + Tauri. My initial mobile recommendation is React Native + Expo for a TypeScript team, compared with Flutter, Kotlin Multiplatform and native UI when constraints warrant. The [platform selection reference](../../plugins/frontend-native-development/skills/native-client-development/references/platform-selection.md) contains first-party sources and actual native verification boundaries. AI interfaces can use complementary [AG-UI/A2UI contracts](../../plugins/ai-development/skills/ai-development/references/interaction-protocols.md); protocol/renderer versions and framework adapters must be checked together.

## Figma community review

I reviewed the supplied Community entries on 2026-10-16. These are external references, not bundled skills or evidence of tool compatibility. The [official catalogue](https://www.figma.com/community/ai-skills?resource_type=skills) includes workflows for Figma's own agent; a familiar skill name does not establish compatibility with a coding-agent MCP client.

| Candidate | Fit and material limits | Current decision |
| --- | --- | --- |
| [better-interface](https://www.figma.com/community/skill/61238/better-interface) | Broad craft review with concrete runtime evidence; the Community version also writes annotation cards and prescribes exact motion values. [The author's MIT repository](https://github.com/jakubkrehel/skills) has a different orchestration version with six required domain owners. | Reference-only: the Community and GitHub versions differ, and the GitHub version requires a six-skill group. |
| [usability-test-guide](https://www.figma.com/community/skill/71690/usability-test-guide) | Neha Kodi's selected-frame moderated discussion guide, with goal-based tasks and neutral probes; writes a guide frame. It prepares research rather than conducting it. | Reference-only: redistribution rights are unestablished, and the workflow requires a compatible Figma host. |
| [analyze-components](https://www.figma.com/community/skill/61009/analyze-components) | Component/style/variable inventory, canvas audit document and repairs, including orphan/instance changes. Long host-specific script/layout guidance. | Targeted software-architecture maintenance only; separate inspection from authorized repair and verify instance/binding preservation. Not a read-only audit by default. |
| [spacing-audit](https://www.figma.com/community/skill/70410/spacing-audit) | Audits and adjusts a prescribed 4/8pt scale. Preserves token bindings and asks before changing a deliberate alternative scale. | Optional focused review; accepted project tokens/density remain authoritative. Not a universal new spacing standard. |
| [balise-ux-writing](https://www.figma.com/community/skill/64048/balise-ux-writing) | Scoped review/rewrite/generate/harmonize modes, preserves product meaning and avoids invented claims. [The author's repository](https://github.com/mrstev3n/balise-skills) declares Apache-2.0; Community and repository versions need comparison at a reviewed pin. | Reference-only: the separately licensed author repository has its own resources and host adapters. |
| [superfuture-design-review](https://www.figma.com/community/skill/65434/superfuture-design-review) | Prioritized broad critique; its frontmatter is named design-review and it overlaps better-interface. Numeric craft preferences need contextual interpretation. | Alternative review reference, without a requirement for a second critique of every screen. |
| [desktop-to-mobile](https://www.figma.com/community/skill/72495/desktop-to-mobile) | Creates a separate 390px mobile frame and menu states, with prescribed stacking/type/navigation transformations. Preserves original frame and existing variants where possible. | Optional responsive exploration; it does not produce or validate native iOS/Android behavior, tablet coverage or arbitrary widths. |

Several entries display the [Community Free Resource License](https://www.figma.com/community-free-resource-license/), which restricts use to the Figma platform and does not grant the redistribution/adaptation rights needed here. I keep those as links; no Community instructions or scripts are bundled. The usability guide's rendered page did not establish a redistribution license. Separately licensed author repositories require their own revision, dependency, resource and behavioral review before acquisition. Source review does not authorize account connections or canvas mutation.

Figma's [official MCP guide](https://developers.figma.com/docs/figma-mcp-server/remote-server-installation/) owns endpoint and client support. The frontend-development declaration does not establish authenticated client/file access. Official Figma skills are available from [mcp-server-guide](https://github.com/figma/mcp-server-guide); the reviewed tree did not expose a root license, so those skills are reference-only.

## Local UI/UX capability owners

Interface-design, ux-writing and usability-research are original local guidance under this repository's license. Together they cover product-grounded interface structure, interaction and visual critique, scoped copy changes, component/token preservation, neutral research tasks and honest observation status. These local methods do not copy Community skill text, scripts or private installed content.

The Community candidates above remain references. The MIT better-interface repository delegates to a six-skill group and differs from the canvas-writing Community version; acquiring that group would add overlapping ownership and dependency/control adaptation. The Apache-2.0 Balise source remains reference-only. I chose focused local owners with shared user/agent access and host-independent evidence boundaries, retaining Figma as an optional surface. This is a scope decision, not a claim that local guidance outperforms those sources. A controlled behavioral comparison has not run.

## Documentation methods

I use technical-writing for cross-type writing craft. The documentation bundle also owns skill and agent-instruction writing: `skill-authoring` is local guidance, while the acquired `writing-for-agents` reference keeps its upstream body and license. The software design description reference in `artifacts` explains current architecture, including structural, runtime, interface and deployment views; software-architecture owns proposed architecture. The artifact system owns artifact contracts, planes, homes, quality and assurance. The local skills import no upstream resources or invocation controls beyond the declared acquired snapshot.

`skill-authoring` is original local guidance for this collection. Its skill anatomy, progressive-disclosure model and authoring loop are informed by Anthropic's [skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) and by the pinned `writing-for-agents` reference; the local method adds the repository's capability boundary, knowledge-ownership rule, cross-plugin composition, evaluation and packaging requirements. No upstream text is copied.

The source review compares [Anthropic doc-coauthoring](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/doc-coauthoring/SKILL.md) and [GitHub documentation-writer](https://github.com/github/awesome-copilot/blob/8bc0f5715b2ddc7901a62fddf144ded30d56de8b/skills/documentation-writer/SKILL.md). Context gathering, reader questions, accuracy and terminology fit; mandatory collaboration/outline approvals do not fit routine authorized upkeep. Diátaxis and Google technical writing inform the authoring method; C4, arc42 and OpenAPI inform architecture coverage. References remain with the skills and do not establish complete standards conformance.

### Skill-writing references

The [Anthropic skills collection](https://github.com/anthropics/skills/tree/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills) provides several useful forms of instruction, rather than one template to reproduce:

| Reference | Useful authoring quality |
| --- | --- |
| [frontend-design](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/frontend-design/SKILL.md) | Connects choices in composition, typography and content to the subject and brief. |
| [mcp-builder](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/mcp-builder/SKILL.md) | Describes a technical method and routes implementation detail to relevant resources. |
| [webapp-testing](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/webapp-testing/SKILL.md) | Makes the path from inspection to action concrete and exposes reusable execution helpers. |
| [doc-coauthoring](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/doc-coauthoring/SKILL.md) | Explains what each stage achieves and checks whether a reader can use the result. |

These references inform original authoring; this review does not acquire more upstream skills or change existing pins. Adopt a writing technique when it clarifies the local method, while retaining the collection's scope, optional composition and proportional execution. Client-specific tools, rigid collaboration counts and technical defaults need their own applicability assessment. Readability and meaningful depth require author judgment and reader feedback; resemblance to an upstream format does not establish effectiveness.

The [Anthropic product management plugin](https://github.com/anthropics/knowledge-work-plugins/tree/33d3dea41a341b341d4f5da2e8801ae0c89be2b8/product-management) supplies further examples of domain explanation, evidence synthesis and recognizable results. Its specification, research, metrics, roadmap and brainstorming methods support different forms of work. Their useful lesson is the connection between a method and its result, rather than common report sections. Fixed idea counts, scoring thresholds, repeated intake and connected-service assumptions remain contextual choices.

The following official plugins were reviewed at [5826794](https://github.com/anthropics/claude-plugins-official/tree/58267944f92187b7d6a1c822165c96c81c864806/plugins):

| Reference | Adopted principle | Boundary |
| --- | --- | --- |
| [frontend-design](https://github.com/anthropics/claude-plugins-official/blob/58267944f92187b7d6a1c822165c96c81c864806/plugins/frontend-design/skills/frontend-design/SKILL.md) | Subject-grounded craft, coherent choices and rendered self-critique. | The external source is retained for comparison only, not acquired or shipped. Aesthetic starting points remain subordinate to the accepted brief and identity. |
| [feature-dev](https://github.com/anthropics/claude-plugins-official/tree/58267944f92187b7d6a1c822165c96c81c864806/plugins/feature-dev) | Evidence-backed feature tracing and a concrete design-to-implementation handoff. | No prescribed agent counts, model/tool bindings, repeated approval gates or numerical review-confidence threshold are imported. Existing verification and delivery methods retain ownership. |
| [claude-md-management](https://github.com/anthropics/claude-plugins-official/tree/58267944f92187b7d6a1c822165c96c81c864806/plugins/claude-md-management) | Assess instructions against the repository and retain only useful durable knowledge. | Local `project-conventions` owns repository-instruction authoring and maintenance; no second authoring skill or scoring template is imported. |

These are source references for original guidance, not newly acquired dependencies. Workflow, craft, technical reference, diagnosis, analysis, artifact production and maintenance need different amounts and forms of explanation. [Structured instructions](../../plugins/documentation/skills/technical-writing/references/structured-instructions.md) describes how to choose those forms; [repository instruction maintenance](../../plugins/sdlc/skills/project-conventions/references/repository-instructions.md) owns the repository audit and durable-learning method.

## Product and capability architecture

The [ownership catalogue](#plugin-ownership) identifies each skill's package. Structural independence has repository/build checks; behavioral adherence remains unverified.

I separate the requested activity, reusable discipline and technical implementation. Activities own the engagement and stopping point; disciplines own decisions and evidence; technical conventions apply those decisions to an accepted stack. Role, applicability and invocation remain independent metadata dimensions. Plugins stay as useful delivery bundles rather than becoming one package per conceptual layer.

| Decision | Ownership and boundary |
| --- | --- |
| Business direction | Business-strategy retains its original strategic model and resources. |
| Product direction | product-direction owns problem evidence, priorities, useful scope, success signals and sequencing. Product-feedback owns evidence synthesis; analyze owns the entry point for engineering requirements, supported by requirements-engineering for substantive elicitation, quality constraints and validation. |
| System and service design | Design-system owns architectural boundaries; backend-design owns service authority, state, failure and consumer contracts. Python conventions retain concrete runtime/persistence mechanics. |
| Interface design | Interface-design owns general information architecture, flows, interaction behavior, visual direction/tokens and evidence-based critique. Application/archetype specialists own domain semantics and product-type patterns; React, native and other technical conventions inform feasible design and implement accepted decisions with compatible primitives. |
| AI design, testing and operations | Ai-development owns application/capability/protocol design; ai-testing owns evaluation strategy/evidence; ai-operations owns AI operating outcomes. Ai-conventions, ai-deepeval-testing and python-ai-observability supply selected Python implementations. Framework and backend deployment expertise remain separate. |
| Navigation | `system` recommends and routes activities; the phase activities each own one stopping point and ask before moving on to the next. `system` describes needed expertise and matches available descriptions, preserving fallback when specialists are absent. No global execution engine is added. |

I reviewed Anthropic's product-brainstorming and roadmap-update skills at [33eeda1](https://github.com/anthropics/knowledge-work-plugins/tree/33eeda1e8fd856455b05479d13a0f85b5f803744/product-management/skills), under its [Apache-2.0 license](https://github.com/anthropics/knowledge-work-plugins/blob/33eeda1e8fd856455b05479d13a0f85b5f803744/LICENSE). They offer problem exploration, assumption testing, outcome-oriented roadmaps and dependency reasoning. Their larger workflow includes fixed ideation counts, connected-tool assumptions and suggested follow-ups that do not fit every bounded development request.

I also reviewed prioritize-features and identify-assumptions-new at [phuryn/pm-skills 07b34f6](https://github.com/phuryn/pm-skills/tree/07b34f64ee828df08953f505b7f747aef85ae7c6/pm-product-discovery/skills), under its [MIT license](https://github.com/phuryn/pm-skills/blob/07b34f64ee828df08953f505b7f747aef85ae7c6/LICENSE). They connect impact, effort, uncertainty and product risk, but prescribe a top-five result or a fixed eight-category treatment and introduce additional skill/framework dependencies. I keep these as reviewed references rather than import their orchestrations or scoring conventions. This is a scope and composition decision, not a demonstrated quality ranking.

product-direction is original local guidance. It uses the accepted product outcomes and existing evidence/decision principles, with optional frameworks and no required research format, tracker, scoring formula or commercial study. Acquired resources retain reviewed pins, licenses and native controls, with scoped adaptations recorded in notices. The same principle guides the visual/backend/AI ownership split: preserve useful technical invariants and explicit preferences without repeating an entire product process in each stack.

Independently installable bundles retain concise essential defaults and discover optional methods through the observed inventory. Missing guidance does not select another stack, authorize installation or eliminate required outcomes. I preserve the seven-phase lifecycle, project foundations, implementation/verification loop and consequential-decision policy. Repository checks do not establish improved routing or application outcomes; see [evaluation status](../../evals/README.md#current-status).

<a id="target-plugin-ownership"></a>

## Database guidance sources

Database methods are original and engine-independent. The three original PostgreSQL skills retain reviewed Neon, Supabase and Microsoft skill references through string metadata and a [package-local source reference](../../plugins/database-postgresql-development/references/sources.md). The package also acquires the Supabase Postgres best-practices skill at a pinned commit as an upstream reference; its bytes are preserved and the builder adds only usage labels and support visibility. No database MCP server is declared. Primary version-matched PostgreSQL documentation controls implementation.

## Identity and access sources

Original identity/access guidance uses inspected Keycloak, Better Auth, Ory Kratos and OpenFGA paths plus current protocol/OWASP references. The table records the revisions inspected and what each informed; no source code, upstream instructions or product defaults are copied. No identity framework or external connection is installed. Security/privacy design lives in sdlc; the lifecycle retains essential reasoning and capability-based selection.

| Project and reviewed revision | Inspected boundary | Guidance informed |
| --- | --- | --- |
| [Keycloak](https://github.com/keycloak/keycloak/blob/7c62788efa63ebe99531f29de41ba9c7bf753c5c/docs/documentation/server_admin/topics/identity-broker/first-login-flow.adoc) | First-broker-login and account-linking flow; Apache-2.0 repository | Account linking needs ownership proof and an explicit identity mapping; email coincidence alone is insufficient. |
| [Better Auth](https://github.com/better-auth/better-auth/blob/fb48619083d292639797eaa3c7168a010f1e3308/packages/better-auth/src/plugins/organization/routes/crud-invites.ts) | Organization invitations and verification conditions; MIT repository | Separate invitation capability, recipient identity, membership and role-grant authority. Defaults vary with configuration. |
| [Ory Kratos](https://github.com/ory/kratos/blob/b86338da04a040247a07f46100a86dcfb3875909/examples/go/session/tosession/main.go) | Session-validation example and first-party self-service documentation; Apache-2.0 repository | Validate sessions through the actual supported boundary and distinguish identity flows from OAuth authorization-server responsibilities. |
| [OpenFGA](https://github.com/openfga/openfga/blob/fb8e7df866742a0c947e3066919ee59ac9e70eea/docs/check/README.md) | Relationship-check semantics; Apache-2.0 repository | Model resource authorization independently of login and reason about inherited relationships and policy evaluation. |

A reference example is not a complete security audit or a reason to select its stack. The OWASP authentication, session and authorization cheat sheets, WebAuthn, the OAuth Security BCP and OpenID Connect Core are the primary references.

## SaaS research sources

The original SaaS methods use selected public Next.js SaaS starter and Wasp Open SaaS schema, administration, dashboard and payment paths. The [package source review](../../plugins/saas-development/references/sources.md) pins inspected revisions and separates useful concerns from starter simplifications. No application code, visual theme or framework choice is imported. Dashboard methods remain generic; the actual component framework is selected separately.

## Governance source approach

The original governance skills connect applicability, system/control decisions and evidence. [Official source references](../../plugins/sdlc/skills/run-compliance-assessment/references/sources.md) identify when to consult GDPR/EDPB and AICPA material. Regulations and restricted criteria are not copied, and no vendor checklist or project template establishes compliance or an attestation outcome.

## TypeScript source selection

[TypeScript conventions source notes](../../plugins/typescript-development/skills/typescript-conventions/references/sources.md) record the reviewed Jeffallan, Wshobson and Microsoft candidates. No upstream fills the cross-runtime foundation without scope mismatch; the original skill retains a narrow boundary and first-party conditional references. Advanced-type tutorials and compiler-maintenance workflows are not acquired. Existing client packages remain independently useful.

## Go source selection

The [Go source review](../../plugins/go-development/skills/go-conventions/references/sources.md) records inspected Samber, madflojo, cxuu and JetBrains candidates. Their topic coverage informs an original concise foundation, but mandatory orchestration/tool installation, broad house rules or linked-group scope do not fit unchanged acquisition. No Go upstream skill or setup script is imported. Conditional primary references cover the accepted toolchain.

## Browser-extension source selection

The [browser-extension source review](../../plugins/browser-extension-development/references/sources.md) records the pinned Quang collection and primary Chrome, WXT, CRXJS and browser-driver contracts. Five original technical skills cover architecture/lifecycle, permissions/security, extension UI, runtime testing and store delivery. They preserve existing workflows, design systems and accepted stacks. The upstream's twelve skills are source references rather than acquired snapshots: correcting their framework, testing and authority examples would require extensive adaptations. No new Agent Depot artifacts, client installation or publisher connection is introduced. Chrome/MV3 is the supported guidance scope; other browsers and store/runtime behavior need their own evidence.

## Plugin ownership

The collection has 21 independent packages and 143 skills: 107 local and 36 acquired. SDLC is the default build; 9 generic packages contain no stack-specific skills, and 12 technical packages are explicitly selected. Artifact commit pins, original resource groups and native invocation controls are preserved. Acquisition destinations follow the owners below; Humanizer and writing-for-agents use documentation-local packaging and the Python MCP wrapper uses Python-local conventions.

Skills carry a small classification layer: `kind` (system, activity, method, workflow or reference), `origin` (local or upstream), `scope`, `invocation` and `role`. Local skills are validated for the required fields; acquired labels come from `agent-depot.json` and are injected at build time without editing upstream bytes. Run `python scripts/skill_map.py --inventory` for the generated maintainer matrix.

A plugin represents a useful installation choice. Workflow, application discipline and supporting capability describe its purpose; generic versus technical describes its applicability. These groups do not impose an execution order or dependencies. Installing a technical package makes expertise available without accepting its technology for a project. Keep accepted choices, select matching guidance from actual inventory and retain useful outcomes when optional specialists are absent.

### Package boundaries

The collection has 9 generic capability packages and 12 optional technical packages. I group specialist tools and operating platforms into two explicit optional packages rather than create a plugin for every tool. Split a package only when independent installation is useful.

| Plugin | Applicability | Skills | Responsibility |
| --- | --- | --- | --- |
| `strategy` | Generic | 12 | Business strategy activities and their shared reasoning model: idea validation, customers, markets, positioning, business models, go-to-market, finances, capital and strategy decisions. |
| `sdlc` | Generic | 44 | Full SDLC: activities, artifact model, software architecture and tactical design, delivery, operations, security, governance, project foundations and verification. |
| `frontend-development` | Generic | 7 | Integrated interface design, UX research, UX writing, usability research and UI journey testing across web, desktop and mobile. |
| `backend-development` | Generic | 6 | Service authority, state, failure, durable work, architecture pattern selection, HTTP and GraphQL contracts, event-driven integration and distributed-systems reasoning. |
| `ai-development` | Generic | 4 | AI application/architecture and protocol design; evaluation methods and programs; AI-specific operating decisions and evidence. |
| `documentation` | Generic support | 6 | Cross-type technical writing craft, intuitive explanation, skill authoring, agent-instruction craft, session handoff and prose editing. |
| `visualization` | Generic support | 3 | Diagrams, presentations and interactive system explanation; preserve executable resources. |
| `backend-python-development` | Technical | 3 | Python/FastAPI/persistence and Python automation; no backend service required for CLI work. |
| `frontend-reactjs-development` | Technical | 5 | React/Next.js/shadcn/Tailwind and their actual component APIs. |
| `browser-extension-development` | Technical | 5 | Chrome/MV3 execution contexts, permissions, extension surfaces, runtime verification and controlled store delivery. |
| `frontend-native-development` | Technical | 1 | TypeScript/Tauri and React Native/Expo, platform lifecycle, packaging and native drivers. |
| `ai-adk-development` | Technical | 11 | Google ADK; preserve the complete upstream suite (architecture, builder, debug, review, style, unit docs, samples, snippets, git, setup). |
| `ai-langchain-development` | Technical | 4 | LangChain/LangGraph and dependencies/persistence as a complete group. |
| `ai-python-development` | Technical | 4 | Python provider/FastMCP adapters, DeepEval evaluation suites and OpenTelemetry AI instrumentation; no required agent framework or hosted backend. |
| `development-tooling` | Technical | 8 | Optional Bash, CLI design, provider-neutral CI/CD pipeline design, browser/load testing, delivery/configuration tooling and lockfile audit implementations. |
| `operations-platforms` | Technical | 6 | Optional JVM, Kubernetes, AWS, infrastructure delivery and AKS expertise; match each skill independently to the actual platform. |
| `database-development` | Generic | 2 | Data contracts, consistency, schema evolution and evidence-led performance methods. |
| `database-postgresql-development` | Technical | 4 | PostgreSQL development, diagnostics, operating mechanics and a reviewed Supabase best-practices skill. |
| `saas-development` | Generic | 6 | Tenant/customer and commercial lifecycle, supporting-service selection, billing and entitlements, organization identity, dashboard design and scoped readiness. |
| `typescript-development` | Technical | 1 | Runtime/module/package contracts and TypeScript implementation verification without React. |
| `go-development` | Technical | 1 | Go module/package, lifecycle, error and verification contracts for services, libraries and CLIs. |

Generic means no required language, framework, provider or platform selection. Comparing technologies, naming optional standards and explaining compatibility remain useful. Concrete implementation and preferred-tool setup belong to technical guidance. Classification must follow the body and its references, not just the metadata label.

### Setup, repository and delivery ownership

| Decision or work | Owner | Boundary |
| --- | --- | --- |
| Requested project setup/adoption | setup in sdlc | Coordinates the agreed foundation work; does not replace product/architecture decisions or authorize feature implementation. |
| Repository structure, configuration contract, local commands, onboarding and applicable checks | project-conventions in sdlc | Owns the foundation outcomes; accepted layout and tooling take precedence. |
| Worktree, branch, staging, commit and PR mechanics | git-contributions in sdlc | Keeps the objective reviewable; does not own runtime/package setup. |
| New product from an idea | greenfield foundation path in `system` | Names which activity writes which standing document per milestone; optional discipline packages deepen the method. |
| CI, versioned artifacts, release/deployment compatibility, promotion and recovery | release in sdlc (delivery domain) | Owns provider-neutral delivery decisions and evidence through the delivery pipeline reference; an unknown target remains an unresolved boundary. |
| Explicit release/readiness engagement | release in sdlc | Coordinates the requested action and stopping point; delivery expertise is optional, not an automatic installation. |
| Python/React/native/AI build, package and configuration mechanics | Matching technical package | Implements accepted decisions with compatible APIs and tools. |
| GitHub Actions, Docker/Compose, registry and checker configuration | development-tooling | Supplies selected implementation details; no implied provider adoption or publication. |
| Signal/recovery requirements, incidents and restoration exercises | sdlc (operations domain) | Owns running-system outcomes; platform and telemetry-backend configuration is optional technical expertise. |
| Artifact contracts, homes and authoritative knowledge | artifacts in sdlc; project-conventions for the repository map | Keeps artifact types, homes, quality and assurance current; architecture explanation and writing craft are separate domain/craft methods. |

A workflow-only setup still establishes applicable onboarding, reproducible commands, meaningful checks and artifact/delivery/recovery expectations. It uses available project facts and tools without promising specialist depth. Missing optional guidance neither deletes these outcomes nor requires installation. Methods are selected by needed capability against observed descriptions, with no cross-plugin filesystem links or automatic explicit-only task invocations.

### Method and implementation responsibilities

| Concern | Generic owner | Technical expertise |
| --- | --- | --- |
| Project foundations | development: foundation outcomes, isolation/readiness and check selection | Accepted language/framework; selected local-service, hook/checker and diagnostics tools |
| Delivery | delivery: artifact identity, trust, promotion and recovery | Selected CI, registry, packaging and deployment implementation |
| AI | ai-development: application design, evaluation method/program and AI operations | Accepted provider/framework, evaluator, instrumentation, protocol SDK and renderer |
| Client experience | frontend-development: visual/interaction decisions and interface evidence | Accepted web/native framework, component primitives and drivers |
| Observability | operations and generic AI operations: meaningful signals, privacy and failure boundaries | Runtime instrumentation, Collector/backend deployment and actual export configuration |
| Application verification | development: journey, workload, fault and completion evidence | Compatible test tools, platform drivers and execution targets |

Concrete preferences belong in explicitly selected technical guidance or project instructions. Conditional interoperability standards do not choose an application stack; implementation must match accepted protocols and installed versions.

### Skill catalogue

Each row has one owner. Local links lead to source; upstream links lead to the exact acquired revision. Preserve every skill's complete resources, licenses, native controls and scope. The dispositions record the separation of method outcomes from technical implementation; each package is checked independently.

<details>
<summary>All 143 skills and their current owners</summary>

| Skill | Origin | Plugin |
| --- | --- | --- |
| [build-strategic-roadmap](../../plugins/strategy/skills/build-strategic-roadmap/SKILL.md) | Local | `strategy` |
| [business-strategy](../../plugins/strategy/skills/business-strategy/SKILL.md) | Local | `strategy` |
| [define-positioning](../../plugins/strategy/skills/define-positioning/SKILL.md) | Local | `strategy` |
| [design-business-model](../../plugins/strategy/skills/design-business-model/SKILL.md) | Local | `strategy` |
| [discover-customers](../../plugins/strategy/skills/discover-customers/SKILL.md) | Local | `strategy` |
| [model-finances](../../plugins/strategy/skills/model-finances/SKILL.md) | Local | `strategy` |
| [plan-go-to-market](../../plugins/strategy/skills/plan-go-to-market/SKILL.md) | Local | `strategy` |
| [raise-capital](../../plugins/strategy/skills/raise-capital/SKILL.md) | Local | `strategy` |
| [review-strategy](../../plugins/strategy/skills/review-strategy/SKILL.md) | Local | `strategy` |
| [run-market-scan](../../plugins/strategy/skills/run-market-scan/SKILL.md) | Local | `strategy` |
| [set-strategy](../../plugins/strategy/skills/set-strategy/SKILL.md) | Local | `strategy` |
| [validate-idea](../../plugins/strategy/skills/validate-idea/SKILL.md) | Local | `strategy` |
| [system](../../plugins/sdlc/skills/system/SKILL.md) | Local | `sdlc` |
| [analyze](../../plugins/sdlc/skills/analyze/SKILL.md) | Local | `sdlc` |
| [analyze-capacity-cost](../../plugins/sdlc/skills/analyze-capacity-cost/SKILL.md) | Local | `sdlc` |
| [application-configuration](../../plugins/sdlc/skills/application-configuration/SKILL.md) | Local | `sdlc` |
| [artifacts](../../plugins/sdlc/skills/artifacts/SKILL.md) | Local | `sdlc` |
| [codebase-design](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/engineering/codebase-design) | Upstream | `sdlc` |
| [define](../../plugins/sdlc/skills/define/SKILL.md) | Local | `sdlc` |
| [deliver](../../plugins/sdlc/skills/deliver/SKILL.md) | Local | `sdlc` |
| [design](../../plugins/sdlc/skills/design/SKILL.md) | Local | `sdlc` |
| [software-security](../../plugins/sdlc/skills/software-security/SKILL.md) | Local | `sdlc` |
| [software-architecture](../../plugins/sdlc/skills/software-architecture/SKILL.md) | Local | `sdlc` |
| [diagnosing-bugs](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/engineering/diagnosing-bugs) | Upstream | `sdlc` |
| [domain-modeling](../../plugins/sdlc/skills/domain-modeling/SKILL.md) | Local | `sdlc` |
| [fix](../../plugins/sdlc/skills/fix/SKILL.md) | Local | `sdlc` |
| [git-contributions](../../plugins/sdlc/skills/git-contributions/SKILL.md) | Local | `sdlc` |
| [grill-me](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/productivity/grill-me) | Upstream | `sdlc` |
| [grilling](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/productivity/grilling) | Upstream | `sdlc` |
| [implement](../../plugins/sdlc/skills/implement/SKILL.md) | Local | `sdlc` |
| [intake](../../plugins/sdlc/skills/intake/SKILL.md) | Local | `sdlc` |
| [letsgo](../../plugins/sdlc/skills/letsgo/SKILL.md) | Local | `sdlc` |
| [whereami](../../plugins/sdlc/skills/whereami/SKILL.md) | Local | `sdlc` |
| [plan](../../plugins/sdlc/skills/plan/SKILL.md) | Local | `sdlc` |
| [product-direction](../../plugins/sdlc/skills/product-direction/SKILL.md) | Local | `sdlc` |
| [project-conventions](../../plugins/sdlc/skills/project-conventions/SKILL.md) | Local | `sdlc` |
| [prototype](../../plugins/sdlc/skills/prototype/SKILL.md) | Local | `sdlc` |
| [release](../../plugins/sdlc/skills/release/SKILL.md) | Local | `sdlc` |
| [requirements-engineering](../../plugins/sdlc/skills/requirements-engineering/SKILL.md) | Local | `sdlc` |
| [research](../../plugins/sdlc/skills/research/SKILL.md) | Local | `sdlc` |
| [retro](../../plugins/sdlc/skills/retro/SKILL.md) | Local | `sdlc` |
| [review](../../plugins/sdlc/skills/review/SKILL.md) | Local | `sdlc` |
| [run-compliance-assessment](../../plugins/sdlc/skills/run-compliance-assessment/SKILL.md) | Local | `sdlc` |
| [run-dependency-maintenance](../../plugins/sdlc/skills/run-dependency-maintenance/SKILL.md) | Local | `sdlc` |
| [run-incident-response](../../plugins/sdlc/skills/run-incident-response/SKILL.md) | Local | `sdlc` |
| [run-operations-review](../../plugins/sdlc/skills/run-operations-review/SKILL.md) | Local | `sdlc` |
| [run-postmortem](../../plugins/sdlc/skills/run-postmortem/SKILL.md) | Local | `sdlc` |
| [run-product-feedback-analysis](../../plugins/sdlc/skills/run-product-feedback-analysis/SKILL.md) | Local | `sdlc` |
| [run-production-readiness-review](../../plugins/sdlc/skills/run-production-readiness-review/SKILL.md) | Local | `sdlc` |
| [run-quality-review](../../plugins/sdlc/skills/run-quality-review/SKILL.md) | Local | `sdlc` |
| [run-security-maintenance](../../plugins/sdlc/skills/run-security-maintenance/SKILL.md) | Local | `sdlc` |
| [run-security-review](../../plugins/sdlc/skills/run-security-review/SKILL.md) | Local | `sdlc` |
| [setup](../../plugins/sdlc/skills/setup/SKILL.md) | Local | `sdlc` |
| [tdd](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/engineering/tdd) | Upstream | `sdlc` |
| [test](../../plugins/sdlc/skills/test/SKILL.md) | Local | `sdlc` |
| [testing-resilience](../../plugins/sdlc/skills/testing-resilience/SKILL.md) | Local | `sdlc` |
| [ux-research](../../plugins/frontend-development/skills/ux-research/SKILL.md) | Local | `frontend-development` |
| [impeccable](https://github.com/pbakaus/impeccable/tree/c3bb418ee38ee49a6b999b7752c1368f3123a2bd/plugin/skills/impeccable) | Upstream | `frontend-development` |
| [interface-design](../../plugins/frontend-development/skills/interface-design/SKILL.md) | Local | `frontend-development` |
| [testing-journey](../../plugins/frontend-development/skills/testing-journey/SKILL.md) | Local | `frontend-development` |
| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/b7d5353e0130feb8c5574ef1251f8a1db1873ccb/.claude/skills/ui-ux-pro-max) | Upstream | `frontend-development` |
| [usability-research](../../plugins/frontend-development/skills/usability-research/SKILL.md) | Local | `frontend-development` |
| [ux-writing](../../plugins/frontend-development/skills/ux-writing/SKILL.md) | Local | `frontend-development` |
| [architecture-patterns](../../plugins/backend-development/skills/architecture-patterns/SKILL.md) | Local | `backend-development` |
| [backend-design](../../plugins/backend-development/skills/backend-design/SKILL.md) | Local | `backend-development` |
| [distributed-systems](../../plugins/backend-development/skills/distributed-systems/SKILL.md) | Local | `backend-development` |
| [event-driven-design](../../plugins/backend-development/skills/event-driven-design/SKILL.md) | Local | `backend-development` |
| [graphql-design](../../plugins/backend-development/skills/graphql-design/SKILL.md) | Local | `backend-development` |
| [rest-api-design](../../plugins/backend-development/skills/rest-api-design/SKILL.md) | Local | `backend-development` |
| [ai-development](../../plugins/ai-development/skills/ai-development/SKILL.md) | Local | `ai-development` |
| [ai-evaluation](../../plugins/ai-development/skills/ai-evaluation/SKILL.md) | Local | `ai-development` |
| [ai-operations](../../plugins/ai-development/skills/ai-operations/SKILL.md) | Local | `ai-development` |
| [ai-testing](../../plugins/ai-development/skills/ai-testing/SKILL.md) | Local | `ai-development` |
| [explain](../../plugins/documentation/skills/explain/SKILL.md) | Local | `documentation` |
| [handoff](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/productivity/handoff) | Upstream | `documentation` |
| [humanizer](https://github.com/blader/humanizer/tree/225a6f39ac85f76ee48dbad772ea4abe4ed6c9d8/.) | Upstream | `documentation` |
| [skill-authoring](../../plugins/documentation/skills/skill-authoring/SKILL.md) | Local | `documentation` |
| [technical-writing](../../plugins/documentation/skills/technical-writing/SKILL.md) | Local | `documentation` |
| [writing-for-agents](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/productivity/writing-for-agents) | Upstream | `documentation` |
| [architecture-diagramming](../../plugins/visualization/skills/architecture-diagramming/SKILL.md) | Local | `visualization` |
| [presentation-building](../../plugins/visualization/skills/presentation-building/SKILL.md) | Local | `visualization` |
| [system-flow-explorer](../../plugins/visualization/skills/system-flow-explorer/SKILL.md) | Local | `visualization` |
| [backend-conventions](../../plugins/backend-python-development/skills/backend-conventions/SKILL.md) | Local | `backend-python-development` |
| [modern-python](https://github.com/trailofbits/skills/tree/82fe8226252622fa807643bdca1710901198553a/plugins/modern-python/skills/modern-python) | Upstream | `backend-python-development` |
| [python-automation-engineering](../../plugins/backend-python-development/skills/python-automation-engineering/SKILL.md) | Local | `backend-python-development` |
| [frontend-conventions](../../plugins/frontend-reactjs-development/skills/frontend-conventions/SKILL.md) | Local | `frontend-reactjs-development` |
| [shadcn](https://github.com/shadcn-ui/ui/tree/6b600cf1ff42f8a746747ea587e52af3ee224643/skills/shadcn) | Upstream | `frontend-reactjs-development` |
| [tailwind-design-system](https://github.com/wshobson/agents/tree/46891e7e60da0e52baf1050b7b6391b64e84c6d9/plugins/frontend-mobile-development/skills/tailwind-design-system) | Upstream | `frontend-reactjs-development` |
| [vercel-composition-patterns](https://github.com/vercel-labs/agent-skills/tree/063bee94c3f4df8453406c830b0a7df0f2860278/skills/composition-patterns) | Upstream | `frontend-reactjs-development` |
| [vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/tree/063bee94c3f4df8453406c830b0a7df0f2860278/skills/react-best-practices) | Upstream | `frontend-reactjs-development` |
| [browser-extension-delivery](../../plugins/browser-extension-development/skills/browser-extension-delivery/SKILL.md) | Local | `browser-extension-development` |
| [browser-extension-development](../../plugins/browser-extension-development/skills/browser-extension-development/SKILL.md) | Local | `browser-extension-development` |
| [browser-extension-security](../../plugins/browser-extension-development/skills/browser-extension-security/SKILL.md) | Local | `browser-extension-development` |
| [browser-extension-testing](../../plugins/browser-extension-development/skills/browser-extension-testing/SKILL.md) | Local | `browser-extension-development` |
| [browser-extension-ui](../../plugins/browser-extension-development/skills/browser-extension-ui/SKILL.md) | Local | `browser-extension-development` |
| [native-client-development](../../plugins/frontend-native-development/skills/native-client-development/SKILL.md) | Local | `frontend-native-development` |
| [adk-agent-builder](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-agent-builder) | Upstream | `ai-adk-development` |
| [adk-architecture](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-architecture) | Upstream | `ai-adk-development` |
| [adk-debug](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-debug) | Upstream | `ai-adk-development` |
| [adk-git](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-git) | Upstream | `ai-adk-development` |
| [adk-review](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-review) | Upstream | `ai-adk-development` |
| [adk-sample-creator](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-sample-creator) | Upstream | `ai-adk-development` |
| [adk-setup](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-setup) | Upstream | `ai-adk-development` |
| [adk-style](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-style) | Upstream | `ai-adk-development` |
| [adk-unit-design](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-unit-design) | Upstream | `ai-adk-development` |
| [adk-unit-guide](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-unit-guide) | Upstream | `ai-adk-development` |
| [adk-verify-snippets](https://github.com/google/adk-python/tree/6be386d8939c4898aa2c0fc8a1f7cb34e7df7904/.agents/skills/adk-verify-snippets) | Upstream | `ai-adk-development` |
| [langchain-dependencies](https://github.com/langchain-ai/langchain-skills/tree/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/langchain-dependencies) | Upstream | `ai-langchain-development` |
| [langchain-fundamentals](https://github.com/langchain-ai/langchain-skills/tree/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/langchain-fundamentals) | Upstream | `ai-langchain-development` |
| [langgraph-fundamentals](https://github.com/langchain-ai/langchain-skills/tree/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/langgraph-fundamentals) | Upstream | `ai-langchain-development` |
| [langgraph-persistence](https://github.com/langchain-ai/langchain-skills/tree/16a992f09ab3ccfb642dd4f08d350d833d1990bf/config/skills/langgraph-persistence) | Upstream | `ai-langchain-development` |
| [ai-conventions](../../plugins/ai-python-development/skills/ai-conventions/SKILL.md) | Local | `ai-python-development` |
| [ai-deepeval-testing](../../plugins/ai-python-development/skills/ai-deepeval-testing/SKILL.md) | Local | `ai-python-development` |
| [mcp-builder](https://github.com/anthropics/skills/tree/8a1541c4a3ffa5a20a5a91de0dcf3f0bab1d1ef4/skills/mcp-builder) | Upstream | `ai-python-development` |
| [python-ai-observability](../../plugins/ai-python-development/skills/python-ai-observability/SKILL.md) | Local | `ai-python-development` |
| [bash-engineering](../../plugins/development-tooling/skills/bash-engineering/SKILL.md) | Local | `development-tooling` |
| [ci-cd-pipelines](../../plugins/development-tooling/skills/ci-cd-pipelines/SKILL.md) | Local | `development-tooling` |
| [cli-development](../../plugins/development-tooling/skills/cli-development/SKILL.md) | Local | `development-tooling` |
| [github-actions-hardening](https://github.com/github/awesome-copilot/tree/143a3d976b3c1603cc8932984d5e1f28501cb5fc/skills/github-actions-hardening) | Upstream | `development-tooling` |
| [performance-testing](../../plugins/development-tooling/skills/performance-testing/SKILL.md) | Local | `development-tooling` |
| [playwright-cli](https://github.com/microsoft/playwright-cli/tree/b85c7a736bb473bf55b584e54a09ffa698d6d871/skills/playwright-cli) | Upstream | `development-tooling` |
| [supply-chain-risk-auditor](https://github.com/trailofbits/skills/tree/82fe8226252622fa807643bdca1710901198553a/plugins/supply-chain-risk-auditor/skills/supply-chain-risk-auditor) | Upstream | `development-tooling` |
| [tooling-conventions](../../plugins/development-tooling/skills/tooling-conventions/SKILL.md) | Local | `development-tooling` |
| [aks-cost-optimization](https://github.com/Azure/AKS-Skills/tree/20bf35201a79b324d2ca3e00e5c82020ff362024/skills/aks-cost-optimization) | Upstream | `operations-platforms` |
| [aws-platform](../../plugins/operations-platforms/skills/aws-platform/SKILL.md) | Local | `operations-platforms` |
| [infra-delivery](../../plugins/operations-platforms/skills/infra-delivery/SKILL.md) | Local | `operations-platforms` |
| [infra-jvm-optimization](../../plugins/operations-platforms/skills/infra-jvm-optimization/SKILL.md) | Local | `operations-platforms` |
| [kubernetes-resource-engineering](../../plugins/operations-platforms/skills/kubernetes-resource-engineering/SKILL.md) | Local | `operations-platforms` |
| [kubernetes-troubleshooting](../../plugins/operations-platforms/skills/kubernetes-troubleshooting/SKILL.md) | Local | `operations-platforms` |
| [database-design](../../plugins/database-development/skills/database-design/SKILL.md) | Local | `database-development` |
| [database-performance](../../plugins/database-development/skills/database-performance/SKILL.md) | Local | `database-development` |
| [postgresql-development](../../plugins/database-postgresql-development/skills/postgresql-development/SKILL.md) | Local | `database-postgresql-development` |
| [postgresql-operations](../../plugins/database-postgresql-development/skills/postgresql-operations/SKILL.md) | Local | `database-postgresql-development` |
| [postgresql-performance](../../plugins/database-postgresql-development/skills/postgresql-performance/SKILL.md) | Local | `database-postgresql-development` |
| [supabase-postgres-best-practices](https://github.com/supabase/agent-skills/tree/c9be0e931b7930f7d02126d04774d904c381e7d7/skills/supabase-postgres-best-practices) | Upstream | `database-postgresql-development` |
| [saas-billing](../../plugins/saas-development/skills/saas-billing/SKILL.md) | Local | `saas-development` |
| [saas-dashboard-design](../../plugins/saas-development/skills/saas-dashboard-design/SKILL.md) | Local | `saas-development` |
| [saas-design](../../plugins/saas-development/skills/saas-design/SKILL.md) | Local | `saas-development` |
| [saas-identity-and-access](../../plugins/saas-development/skills/saas-identity-and-access/SKILL.md) | Local | `saas-development` |
| [saas-readiness](../../plugins/saas-development/skills/saas-readiness/SKILL.md) | Local | `saas-development` |
| [saas-supporting-services](../../plugins/saas-development/skills/saas-supporting-services/SKILL.md) | Local | `saas-development` |
| [typescript-conventions](../../plugins/typescript-development/skills/typescript-conventions/SKILL.md) | Local | `typescript-development` |
| [go-conventions](../../plugins/go-development/skills/go-conventions/SKILL.md) | Local | `go-development` |

</details>

### Resource and invocation closure

Keep the retained Matt methods together with their real dependencies: `grill-me` with its target `grilling`, `tdd`, `diagnosing-bugs` and `codebase-design` remain in `sdlc`; `handoff` and `writing-for-agents` live in `documentation`. Local `research`, `domain-modeling`, `prototype` and `retro` replace the former acquisitions and keep their names so existing explicit workflows still resolve. Humanizer lives in documentation without making prose editing a hard dependency of development. Use Humanizer when available; ordinary writing still proceeds without it.

Shared framing and owned Markdown references are checked within each package. Development uses system; documentation uses its package README plus technical-writing, skill-authoring and writing-for-agents; strategy and operations remain self-contained without duplicated composition files. Optional methods are selected by capability, and no shared file outside the package is required. Keep the complete Humanizer, diagram/presentation/explorer, supply-chain scripts, AKS references, ADK pair and LangChain group. Moving an acquired skill changes its destination and may require adaptation changes, but its reviewed source pin, license and native controls remain authoritative.

Figma remains optional tooling declared by frontend-development; the React technical package has no inherited Figma endpoint. Tool availability and authorized file access are separate from installing interface methods. Distribution uses complete built plugins. The legacy symlink helper is a migration aid for local skills and does not establish package independence.

### Verification coverage

The assignment covers 125 local skills and 30 distinct acquired skills exactly once, with no omissions or duplicate owners.

All packages build together with `--all` and independently with explicit selection. Package checks verify inventories, local-resource parity, notices, required framing, and transitive owned Markdown links staying inside their bundle. CI also checks the default sdlc-only build. These checks do not establish agent behavior; behavioral evaluations remain deferred.

### Capability-based composition

The [concepts page](../concepts.md#connections) owns the explanation of capability selection, outcome responsibility and absent-specialist fallback. Shared workflow instructions describe expertise rather than hardcoded cross-package skill names; local entry points use the same direction. Strategy and operations retain concise in-bundle composition framing. Required internal resources and retained upstream dependency groups remain precise references.

Absent guidance falls back to project evidence, general expertise and appropriate primary sources while keeping acceptance and verification standards. A concrete decision or unavailable execution target can block dependent work; a missing skill alone cannot. Client discovery and metadata support are observed capabilities, not assumptions. Packaging and installation are documented separately from behavioral routing/absence evidence.
