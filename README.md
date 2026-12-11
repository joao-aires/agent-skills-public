# Conditor

> **The method your agents build products with.**

Conditor is a product-development methodology for coding agents, packaged as agent skills. You ask for a piece of work in plain language. The agent classifies it, runs the activities its route needs, writes the standard documents where your project keeps them, and stops to ask before each next step.

[![CI / Plugins](https://github.com/joao-aires/agent-skills-public/actions/workflows/validate.yml/badge.svg)](https://github.com/joao-aires/agent-skills-public/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/github/license/joao-aires/agent-skills-public.svg)](LICENSE)

![Conditor in one picture: strategy, product, delivery and operations; the strategy and sdlc plugins; the core and stacks lines; and the activity, artifact and evidence spine](docs/images/conditor-overview.svg)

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

| Page | Answers |
| --- | --- |
| [Concepts](docs/concepts.md) | Why is it designed this way? |
| [Usage](docs/usage.md) | What happens when I ask for something? |
| [Reference](docs/reference.md) | Which activity, route, document or home? |
| [Installation](docs/installation.md) | How do I install it in my client? |
| [Evaluation suite](evals/README.md) | What has been tested, and what has not? |
| [Maintainer guide](docs/maintainer-reference.md) | How do I change, check and release the collection? |

## Status and limits

This is a personal collection, published as is. It holds instructions and resources only: no applications, credentials, connected services or deployment automation. CI checks manifests, links and packaging. Behavioral evaluation is partial: the [evaluation suite](evals/README.md) records what ran and what remains unverified.

Issues are welcome; open one before a pull request. Report security problems through [private vulnerability reporting](https://github.com/joao-aires/agent-skills-public/security/advisories/new). See [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md) and the [CHANGELOG](CHANGELOG.md).

Repository-authored material is MIT licensed. Acquired skills keep their upstream licenses, recorded in the [source catalogue](docs/maintainers/sources.md).
