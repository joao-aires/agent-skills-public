---
name: ai-conventions
description: >-
  Method for Python AI implementation: model and provider adapters, Gemini integration and
  standalone FastMCP interfaces with version-matched APIs, keeping established providers and
  frameworks. Applies when Python code calls a model provider, an MCP server is built or
  changed in Python, or an AI integration in a Python codebase needs implementation or review.
user-invocable: false
metadata:
  kind: method
  domain: ai
  phase: cross-phase
  scope: stack-specific
  invocation: both
  stack: Python, Gemini, standalone FastMCP
---

# Apply the selected AI stack

Use the AI contract and evaluation connection under [Composition](#composition) for task contracts, authority and evaluation; without it, retain explicit success/failure, authorization and quality evidence in the application. This guidance owns technical defaults and integration choices, not product scope or quality commitments. Preserve an accepted provider/framework unless changing it is requested or a consequential decision is reopened.

## Implement the accepted provider boundary

Use the application's Python adapter and a locked, compatible SDK. Keep provider configuration and credentials at that boundary, and translate SDK responses into the application's result and failure semantics:

- Complete and incomplete output.
- Refusals and tool requests.
- Transport errors and other supported failure states.

Domain code should not need to infer success from provider-specific fields. Follow the accepted framework choice; use the agent framework connection under [Composition](#composition) for that framework, without adding either family to a direct SDK integration.

For streaming, decide how the application assembles partial output, signals completion and handles interruption. Verify the selected SDK's actual lifecycle rather than assuming a stream of text has the same contract as a complete response. Preserve enough operation identity to diagnose a retry without repeating a consequential tool action.

Prefer Gemini for low-cost LLM and transcription experiments.

- Verify current capabilities, quota, pricing and data-handling terms for the selected model/account before live use; free-tier eligibility is not a promise that all calls are free.
- Keep settings and credentials in configuration and domain behavior testable without the provider.
- Uploaded-audio transcription and streaming voice need different implementations and evidence.

## Implement Python MCP with version-matched APIs

Use [MCP builder](../mcp-builder/SKILL.md) for protocol implementation.

- Prefer Python and standalone fastmcp (`uv add fastmcp`, `from fastmcp import FastMCP`) with a tested compatible production version.
- Its API differs from the MCP SDK's mcp.server.fastmcp; check Context, lifecycle, authentication and transport against the selected standalone version.
- Preserve an existing server until migration is in scope.

Reuse authorized application services. Verify discovery, contracts, denied access, resource ownership, side effects and transport/lifespan cleanup; use the AI contract and evaluation connection for the method. An MCP-only server requires protocol and application evidence rather than model-quality evaluation.

## Integrate without owning the application

Coordinate Python SDK/instrumentation ownership to avoid duplicate spans and protect sensitive inputs at source.

- Use the accepted export backend and compatible library versions. Use the observability connection for signal meaning and Collector or backend setup.
- Keep evaluation cases and scorers runnable without those services.

| Selected implementation | Guidance |
| --- | --- |
| DeepEval evaluation | [DeepEval testing](../ai-deepeval-testing/SKILL.md) |
| OpenTelemetry instrumentation | [Python AI observability](../python-ai-observability/SKILL.md) |

Neither choice selects a hosted service. An installed SDK does not establish interoperability or answer quality.

For an accepted AG-UI/A2UI integration, read [version-matched interaction integration](references/interaction-integration.md) and use the chosen framework's compatible adapter. Keep technical configuration, actual stream/render checks and unavailable capabilities explicit.

## Composition

- **Stack.** For an accepted agent framework such as ADK, LangChain or LangGraph, use installed stack expertise for that framework when it is available.
- **Discipline.** For AI task contracts, authority and evaluation method, use installed AI development and evaluation expertise when it is available.
- **Operations platform.** For signal meaning and Collector or backend setup, use installed observability expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
