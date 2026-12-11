# AI development plugin: application method, evaluation and operations

The `ai-development` plugin carries provider-independent guidance for AI-enabled applications. Use it when a task needs inference, generation, retrieval or agent behavior and the question is how to bound it, how to know whether it works, or how to operate it. It does not select a framework, provider or evaluation SDK, and it does not own the delivery decision.

## Skills

All four skills are methods. Each answers a different question.

| Skill | Owns | Stops at |
| --- | --- | --- |
| [ai-development](skills/ai-development/SKILL.md) | Task boundary, model-versus-code split, result design, context, retrieval, tools, harnesses, protocols and verification needs | Choosing a vendor SDK or authorizing live actions |
| [ai-testing](skills/ai-testing/SKILL.md) | What to evaluate: acceptance levels, cases, slices, measures, graders and what each evidence level proves | Program scheduling, gating or production sampling |
| [ai-evaluation](skills/ai-evaluation/SKILL.md) | The evaluation program: claims, datasets, baselines, experiments, CI gates, red-team coverage and a go or no-go recommendation | Merge, deployment or publication authority |
| [ai-operations](skills/ai-operations/SKILL.md) | Observability, quality monitoring, latency and cost, provider limits, drift, rollout and recovery | Application design or release approval |

A typical path: design with `ai-development`, set acceptance with `ai-testing`, run the program with `ai-evaluation` for a release or product claim, and turn production failures found by `ai-operations` into regression cases.

## Optional expertise and fallback

A stack package, when installed, owns the runner, SDK and instrumentation for the selected framework. Without one, the agent uses the project's existing tooling and the provider's primary documentation; the acceptance standards stay the same. Application verification (contracts, authorization, accessibility, persisted journeys) and the release decision belong to the project's testing and delivery capabilities. Results update the existing change or verification record.

## Boundaries

- Evaluation evidence supports a decision. It does not authorize merge, deployment, publication or live mutation.
- A component score or simulated user supports a narrower claim than a live end-to-end journey.
- The package needs no hosted evaluation service, synthetic data or particular library.

## Authority and optional tools

The package declares no MCP servers. Live provider calls, dataset publication, production sampling and red-team activity need scope from the request, approved data and account access.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit `skills/*/SKILL.md` and their `references/`. Update this README when the four-way split or an evidence boundary changes.
