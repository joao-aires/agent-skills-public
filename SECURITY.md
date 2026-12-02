# Security policy

## What this repository ships

This repository contains instructions, references and small local tooling. It does not run a hosted service, ship a generated application, hold credentials or configure a deployment. Installing a bundle gives a coding agent additional instructions and resources; it does not grant authority to merge, deploy, publish or contact users.

Some packages declare optional remote MCP endpoints. A declaration is not a connection: the client and the user still authenticate it. The `sdlc-mod` integration is local OpenCode state aid.

## Reporting a vulnerability

Use [GitHub private vulnerability reporting](https://github.com/joao-aires/agent-skills-public/security/advisories/new). Do not open a public issue for a suspected vulnerability.

Include the affected revision, bundle and file, the client and version, what an attacker could do, and the smallest reproduction you can share. Remove credentials, customer data and private repository content from the report.

There is no response-time commitment. Security fixes land on `main` and in the next built distribution. This project does not maintain separate security backports for older tags or generated marketplace revisions.

## Scope

In scope:

- Instructions that can cause unsafe actions without a decision, scope or authority boundary.
- Prompt-injection content in an acquired skill, reference or package resource.
- A package resource or build output that escapes its package, hides its origin or changes without the recorded pin.
- Tooling that mutates user configuration, exfiltrates data or weakens a validation check.
- A documented install or update route that would load untrusted content as if it were this repository's package.

Out of scope:

- A model ignoring or misfollowing a skill. That is a behavior question; record it through the evaluation suite instead.
- Vulnerabilities in a client, model provider or third-party MCP server. Report those to the owning project.
- Missing authorization in a user's application that the guidance did not create.
- A user installing an unbuilt source directory, a fork or an unverified copy and treating it as a reviewed release.

## Prompt injection and acquired content

Skills are instructions. A hostile instruction can ask an agent to read secrets, write outside the workspace, change permissions or call a tool. Treat acquired and third-party content as untrusted input even when it is useful:

- Install from this repository's generated distribution or a build you produced, not from an arbitrary copy.
- Inspect the package, its notices and the [source catalogue](docs/maintainers/sources.md) when provenance matters.
- Keep credentials out of agent-readable files and prefer the narrowest account and scope.
- Require a decision before external writes, deployments, publishing and destructive operations.
- Treat a client hook, command or MCP server as executable surface; review it before enabling it.

Acquired files are pinned and checked in CI. A pin establishes which bytes were reviewed, not that the content is safe for every use.

## MCP scope

Declared endpoints include design tools and project-management systems. Each connection acts as the signed-in user and inherits that account's permissions. The declarations do not establish access, and connecting one does not expand the requested action scope.

Connect only the system the work needs, verify the intended workspace, project or repository, and prefer a read-only endpoint when the task only inspects work. Do not send confidential designs, source or customer data to a third-party service without permission.

## Dependency and build integrity

CI verifies committed upstream snapshots offline, validates manifests and pins, checks package resource closure and builds each bundle independently. Client discovery, account setup and agent adherence remain separate. A passing build does not establish that a client loaded the package or that the agent followed it.
