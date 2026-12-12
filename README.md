# Conditor

> **Your coding agent, working the way good software teams work.**

Conditor gives your coding agent the same proven process every time, at the depth each job needs, with a record your team can read. It is a set of agent skills, so it runs on the model, harness and client you already use.

[![CI / Plugins](https://github.com/joao-aires/agent-skills-public/actions/workflows/validate.yml/badge.svg)](https://github.com/joao-aires/agent-skills-public/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/github/license/joao-aires/agent-skills-public.svg)](LICENSE)

![Same model, same harness: alone, the agent improvises and leaves code you must re-check; with Conditor, it follows the same route, asks at set points and leaves the code, the why and the proof](docs/images/conditor-contrast.svg)

<details>
<summary>See the full lifecycle</summary>

![The seven phases as a ring around intake, with the epic, feature, bug and incident routes, each phase's main document, the stops where the agent asks, and the expertise around every phase](docs/images/lifecycle-ring.svg)

Every request enters at `intake`, and its work type decides which phases run fully, which get a recorded check and which are skipped.

</details>

<details>
<summary>See it on a real request</summary>

![Feature: intake, analyze and design edit the SRS and SDD in place under the ECR, then implement, test, review and release](docs/images/scenario-feature.svg)

A feature edits the requirements and design in place, then is built, tested, reviewed and released. [Usage](docs/usage.md) walks through all eight scenarios.

</details>

## Why use it

- **A proven process every time.** The phases, documents and change control come from software engineering standards, not from whatever the agent improvises in a session.
- **The right depth for the work.** `intake` classifies each request as one of eight work types, so a small bug takes a short route and a new product the full one.
- **Output your team can read and trust.** Each change arrives with standard documents, tests, an independent review and evidence, and merging waits for your go-ahead.

| Role | What it brings |
| --- | --- |
| Developer | Less babysitting: the right questions up front, a summary with evidence to review, and documents written as part of the work |
| Tech lead or architect | Design reviewed before code, decision records, and the same approach across everyone's agents |
| Product manager | Vague requests clarified at intake, and production signals turned into new work |
| QA | Acceptance criteria, a test plan and evidence for every change |
| SRE or security | Review depth set by risk, and incidents followed by postmortems and follow-ups |
| Engineering manager | One way of working across agents, and an audit trail as a by-product |

For the business, the method is built so that more of the agents' speed reaches production, with less rework and no lock-in.

## Install

In Claude Code:

```bash
claude plugin marketplace add joao-aires/agent-skills-public
claude plugin install sdlc@agent-skills-public
```

Then run `/sdlc:setup` once in your repository. [Installation](docs/installation.md) covers Codex, VS Code, OpenCode, Pi and building from source.

## First request

Open your repository, start a new session and say what you want:

```text
Users want to share a saved search with a colleague, read-only.
```

`intake` classifies it as a feature, edits the requirements and design in place, then builds, tests and reviews the change. At each step the agent shows what it wrote and where, and asks before going on. Merging and deploying need your go-ahead. [Usage](docs/usage.md) walks through eight scenarios, from a new application to an incident.

## What you get

The collection has 21 plugins: 9 generic plugins and 12 technical ones. Each installs on its own, and none requires another.

| Line | Plugins | Use them for |
| --- | --- | --- |
| Core | [sdlc](plugins/sdlc/) (the default), [strategy](plugins/strategy/), [documentation](plugins/documentation/), [visualization](plugins/visualization/), and the discipline packs [frontend-development](plugins/frontend-development/), [backend-development](plugins/backend-development/), [database-development](plugins/database-development/), [ai-development](plugins/ai-development/), [saas-development](plugins/saas-development/) | The method from strategy to operation, plus writing, diagrams and stack-neutral design depth |
| Stacks | [frontend-reactjs-development](plugins/frontend-reactjs-development/), [frontend-native-development](plugins/frontend-native-development/), [backend-python-development](plugins/backend-python-development/), [database-postgresql-development](plugins/database-postgresql-development/), [ai-python-development](plugins/ai-python-development/), [ai-adk-development](plugins/ai-adk-development/), [ai-langchain-development](plugins/ai-langchain-development/), [browser-extension-development](plugins/browser-extension-development/), [typescript-development](plugins/typescript-development/), [go-development](plugins/go-development/), [operations-platforms](plugins/operations-platforms/), [development-tooling](plugins/development-tooling/) | Expertise for a technology your project has chosen |

## Read more

[Concepts](docs/concepts.md) explains the design, [usage](docs/usage.md) walks through scenarios, the [reference](docs/reference.md) holds the lookup tables and [installation](docs/installation.md) covers every client. The [evaluation suite](evals/README.md) records what has been tested, and the [maintainer guide](docs/maintainer-reference.md) covers changing and releasing the collection.

## Status and limits

This is a personal collection, published as is. It holds instructions and resources only: no applications, credentials, connected services or deployment automation. CI checks manifests, links and packaging. The evaluation suite compares runs with and without Conditor, and those results are not yet published.

Issues are welcome; open one before a pull request. Report security problems through [private vulnerability reporting](https://github.com/joao-aires/agent-skills-public/security/advisories/new). See [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md) and the [CHANGELOG](CHANGELOG.md).

Repository-authored material is MIT licensed. Acquired skills keep their upstream licenses, recorded in the [source catalogue](docs/maintainers/sources.md).
