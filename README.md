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

## What the evals show

![Same four requests on Claude Code with Haiku and OpenCode with hy4-flash, without and with sdlc: checking in before code went from 0% to 100%, requirements before code from 0% to 100%, a recorded design decision from 17% to 100%, loading the installed expertise from 0% to 79%, tests with the change from 8% to 83%, an independent review from 0% to 61%, a durable record from 8% to 100%, and a spike that stays an investigation from 0% to 67%](docs/images/process-outcomes.svg)

Without `sdlc`, both agents changed the code in their first turn, rarely left a record or tests, never had the change reviewed and never loaded the TypeScript and testing skills they had installed. With it, the same models asked before coding, wrote down the requirements and the design decision, used the expertise for the stack in scope, and tested and reviewed the change in most runs on both clients. Agreeing on the change first and following the same steps each time leaves less to correct in a second round. The [method, per-client results and limits](evals/README.md#process-outcomes-with-and-without-sdlc) are with the evaluation suite.

## Why use it

- **A proven process every time.** The phases, documents and change control come from software engineering standards, not from whatever the agent improvises in a session.
- **The right depth for the work.** `intake` classifies each request as one of eight work types, so a small bug takes a short route and a new product the full one.
- **Output your team can read and trust.** Each change arrives with standard documents, tests, an independent review and evidence, and merging waits for your go-ahead.

| Role | What it brings |
| --- | --- |
| Developer | Less babysitting, and a summary with evidence to review |
| Tech lead or architect | Design reviewed before code, and decision records |
| Product manager | Vague requests clarified at intake; production signals become new work |
| QA | Acceptance criteria, a test plan and evidence for every change |
| SRE or security | Review depth set by risk; postmortems after incidents |
| Engineering manager | One way of working across agents, with an audit trail |

[Concepts](docs/concepts.md#what-does-it-bring-and-to-whom) has the longer case.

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

A short session bootstrap sends the request to `intake`, which classifies it as a feature and opens its work record, an ECR under `docs/changes/`. The agent then updates the requirements and design, stopping for you to check each, and builds, tests and reviews the change before asking you again. Merging needs your go-ahead. [Usage](docs/usage.md) walks through eight scenarios.

The work record shows where the work is and, step by step, which skills the agent consulted. To drive activities yourself, set `CONDITOR_BOOTSTRAP=off` and name one, such as `/sdlc:intake`; on clients without the bootstrap, start that way. [Installation](docs/installation.md#session-bootstrap) covers each client.

## What you get and read more

`sdlc` is the method; add `strategy` for the business side and a technical plugin for your stack. The [reference](docs/reference.md#plugins) lists all 21 plugins.

[Concepts](docs/concepts.md) explains the design, [usage](docs/usage.md) the scenarios, the [reference](docs/reference.md) the lookup tables, and the [maintainer guide](docs/maintainer-reference.md) how to change the collection. The [evaluation suite](evals/README.md) records what has been tested.

## Status and limits

A personal collection, published as is: instructions and resources only, with no applications, credentials or deployment automation. CI checks structure. Agent behaviour has been tried on small apps with Claude Code and OpenCode, not measured at scale; the [evaluation limits](evals/README.md#recorded-evidence-and-limits) record what was run.

Issues are welcome; open one before a pull request. Report security problems through [private vulnerability reporting](https://github.com/joao-aires/agent-skills-public/security/advisories/new). See [CONTRIBUTING](CONTRIBUTING.md), [SECURITY](SECURITY.md) and the [CHANGELOG](CHANGELOG.md).

Repository-authored material is MIT licensed. Acquired skills keep their upstream licenses, recorded in the [source catalogue](docs/maintainers/sources.md).
