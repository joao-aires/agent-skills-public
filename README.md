# Conditor

> **The method your agents build products with.**

Conditor (Latin: founder, builder) is a product-development methodology for coding agents: independently installable activities, artifacts and evidence that take work from business strategy and product definition through design, implementation, verification and operation. Each activity states its outcome, its stopping point and the evidence that completes it.

The repository is `agent-skills-public`; Conditor is the collection it publishes. The collection was previously named Staff.

[![CI / Plugins](https://github.com/joao-aires/agent-skills-public/actions/workflows/validate.yml/badge.svg)](https://github.com/joao-aires/agent-skills-public/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/github/license/joao-aires/agent-skills-public.svg)](LICENSE)

## Who it is for

Developers and teams who use a coding agent such as Claude Code, Codex, OpenCode, Pi or VS Code with GitHub Copilot and want repeatable engineering judgment: scoped work, durable artifacts and verification instead of a new improvisation each session.

The repository is maintained for my own work and published as-is. Manifest, link and packaging tests run in CI; behavioral coverage is partial and recorded in the [evidence page](docs/evidence.md).

## What you get

The `sdlc` bundle covers the full lifecycle. Add other bundles only for the capabilities the work needs. Every bundle installs independently.

| Bundle group | Includes | Use it for |
| --- | --- | --- |
| Full lifecycle | [sdlc](plugins/sdlc/) | Planning, requirements, design, implementation, testing, delivery, operations, security and governance |
| Product and interface | [strategy](plugins/strategy/), [frontend-development](plugins/frontend-development/), [frontend-reactjs-development](plugins/frontend-reactjs-development/), [frontend-native-development](plugins/frontend-native-development/) | Product direction, interface design and frontend delivery |
| Services, data and platforms | [backend-development](plugins/backend-development/), [backend-python-development](plugins/backend-python-development/), [database-development](plugins/database-development/), [database-postgresql-development](plugins/database-postgresql-development/), [saas-development](plugins/saas-development/), [browser-extension-development](plugins/browser-extension-development/) | Service contracts, persistence, SaaS behavior and browser extensions |
| AI systems | [ai-development](plugins/ai-development/), [ai-python-development](plugins/ai-python-development/), [ai-adk-development](plugins/ai-adk-development/), [ai-langchain-development](plugins/ai-langchain-development/) | AI feature design, evaluation, operation and implementation |
| Delivery and stack expertise | [operations-platforms](plugins/operations-platforms/), [development-tooling](plugins/development-tooling/), [typescript-development](plugins/typescript-development/), [go-development](plugins/go-development/) | Platforms, CI/CD, diagnostics and language guidance |
| Communication and explanation | [documentation](plugins/documentation/), [visualization](plugins/visualization/) | Writing craft, agent-instruction craft, diagrams and interactive explanation |

The collection has 21 plugins with 140 skills: 9 generic plugins and 12 technical ones. `sdlc` alone has 41 skills, and `strategy` has 12. Technical guidance applies only when the project has accepted the matching technology. The optional [sdlc-mod](integrations/sdlc-mod/) local state aid for OpenCode is separate from the plugin bundles.

## Quickstart

The repository is a Claude Code plugin marketplace. Its catalog installs the complete built bundles that CI publishes to the generated `claude-marketplace` branch, which also holds a Codex catalog. You do not need this checkout to install them.

**Claude Code**

```bash
claude plugin marketplace add joao-aires/agent-skills-public
claude plugin install sdlc@agent-skills-public
```

**Codex**

```bash
codex plugin marketplace add joao-aires/agent-skills-public --ref claude-marketplace
```

Open the plugin browser in a supported Codex client, install `sdlc` from Agent Skills Public, then start a new session.

**Local build, one command**

From a checkout with the [validation dependencies installed](docs/installation.md#build-the-bundles):

```bash
python scripts/install_local.py --plugin sdlc --destination ./built-plugins --client claude
```

The script builds the selected bundles, prints the exact client command or configuration fragment, and writes only the build destination. It does not edit your client configuration. [Installation](docs/installation.md) covers every client route, updates and uninstall.

### First useful result

Open an application repository and start a new session so the client discovers the installed skills. Then request an activity by name and state the outcome and stopping point:

```text
Use implement to add read-only sharing to saved searches. Preserve the existing
architecture, UI and private defaults. Ask about consequential decisions,
state reversible assumptions and prepare a PR without merging.
```

In Claude Code the explicit form is `/sdlc:implement`; in Codex, select `implement` in the skill picker. A plain request such as "Use implement to..." works where the client supports selection by name.

Expect the agent to inspect the repository, ask only about choices that materially change the result, make reversible assumptions explicit, implement a working slice and report checks and gaps. It stops where you asked it to; merge, deployment and external writes need separate authority.

If you do not know which activity fits, use `/sdlc:system` or ask `system` for help.

### Where to start

Most work enters at one of these activities and moves on when its stopping point is reached:

1. **`intake`** decides whether a request or ticket is ready, needs clarification, needs a product decision, is deferred or is rejected, and assigns a risk tier.
2. **`analyze`** turns a ready request into testable requirements. **`design`** settles consequential choices with options and a recorded decision, before any code.
3. **`plan`** defines milestones, answers "are we ready for this milestone?" and breaks it into tickets.
4. **`implement`** builds one ticket to a pushed change with green checks. **`test`** gathers evidence, and **`review`** reports findings on the diff.
5. **`release`** prepares a readiness assessment or carries out an authorized delivery.

A defect goes straight to `fix`, and a live incident to `run-incident-response`. A new product follows the greenfield foundation path through the same activities: `plan` sets the purpose, `analyze` and `design` write the standing documents the first milestone needs, `setup` lays the foundations and `plan` answers whether the milestone is ready. [Usage](docs/usage.md) covers more paths.

## How it works

![Conditor in one picture: strategy, product, delivery and operations; the strategy and sdlc plugins; the core and stacks lines; and the activity, artifact and evidence spine](docs/images/conditor-overview.svg)

An **activity** is the requested engagement: what it produces and where it deliberately stops. An **artifact** is the durable output, with a type, home, maturity and owner. **Evidence** is what lets the next reader trust the claim: checks, observations, review and explicit limits.

A small fix can stay as a compact change record. A consequential design gets a proposal and linked views. An incident gets an incident record and a reviewed postmortem. The shape changes with the work; the activity, artifact and evidence chain does not.

![Work moves from strategy and product direction through the intake gate into seven delivery phases and operations, and operations evidence reopens product and strategy decisions](docs/images/lifecycle-intake.svg)

The second picture shows how work moves, not a compulsory sequence of skill invocations. `intake` is the gate: only ready work enters delivery. Enter at the activity the work needs, repeat implementation and verification as evidence demands, and reopen earlier decisions when product or operating evidence changes. [SDLC coverage](docs/concepts.md) explains the phases and entry points.

## Evidence and limits

The [evidence page](docs/evidence.md) explains what the evaluation suite measures, what it does not, and how to run it. The [evaluation suite notes](evals/README.md#recorded-evidence-and-limits) hold the current case inventory, recorded runs and known limits.

In short: the suite checks routing and artifact quality on fixture-scale work with one model, through configured skill sources rather than an installed marketplace. It does not establish application correctness, production readiness, compliance or behavior in every client. No model runs on pull requests.

## Documentation map

Start with the [documentation map](docs/README.md) for the full set by reader need.

| Guide | Question it answers |
| --- | --- |
| [Installation](docs/installation.md) | How do I build, load, update and uninstall the bundles? |
| [Usage](docs/usage.md) | Which activity should I request, and what should I expect? |
| [Worked examples](examples/README.md) | What do an idea, a design and an incident look like as artifacts? |
| [Concepts](docs/concepts.md) | How do activities, artifacts, evidence and plugins fit together? |
| [Factory use](docs/concepts.md#how-does-conditor-fit-a-software-factory) | How do I run Conditor with queued agent work? |
| [SDLC coverage](docs/concepts.md) | Where does each capability fit in the lifecycle? |
| [Artifacts skill](plugins/sdlc/skills/artifacts/SKILL.md) | How do I record a change, choose a home and hand off work? |
| [Evidence](docs/evidence.md) | What does the eval suite measure, and what are its limits? |
| [Maintainer reference](docs/maintainer-reference.md) | How do I change, validate and evaluate the collection? |
| [Release process](docs/maintainers/releases.md) | How do I version, tag and publish a bundle? |
| [Migration](docs/migration.md) | How do I replace an older installation or skill name? |

## Contributing, security and support

Issues are welcome for defects, installation problems and focused questions. Pull requests need prior discussion: open or comment on an issue first so scope and ownership are clear. Acquired upstream files are immutable inputs and are not edited directly. [CONTRIBUTING](CONTRIBUTING.md) states the contribution model, local checks and review expectations.

Report security problems through [GitHub private vulnerability reporting](https://github.com/joao-aires/agent-skills-public/security/advisories/new), not a public issue. [SECURITY](SECURITY.md) covers prompt-injection and MCP scope.

There is no response-time commitment. Use [GitHub Issues](https://github.com/joao-aires/agent-skills-public/issues) for support; [CHANGELOG](CHANGELOG.md) records unreleased repository changes and explains the per-plugin version model.

## Status and limits

This is a maintained personal collection, not a supported product or a compliance control. It contains instructions and resources only: no generated applications, configured MCP servers, credentials or deployment automation. Optional MCP endpoints are declared in plugin manifests; declaring one does not connect it. The `sdlc-mod` integration is a local state aid and does not grant or record authority.

Guidance is versioned here and installed from a build. A client's discovery, invocation controls and instruction adherence depend on its version and configuration. Behavioral evaluation is incomplete: the [evidence page](docs/evidence.md) and [evaluation notes](evals/README.md#recorded-evidence-and-limits) record which scenarios ran, what they observed and what remains unverified. Package checks do not establish application correctness, production readiness or compliance.

## License and provenance

Repository-authored material is MIT licensed; see [LICENSE](LICENSE). Acquired skills retain their upstream licenses. Generated bundles include per-skill notices, and the [source catalogue](docs/maintainers/sources.md) records origins, pins and adaptations.
