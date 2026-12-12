# Backend development plugin: service behavior and interface contracts before implementation

The `backend-development` plugin carries framework-independent backend reasoning: what a service promises, how it keeps state correct under concurrency and failure, which structure fits, and what each published contract may change. Use it when a backend change needs a decision that outlives the code: a new operation, a changed durable effect, a new integration style or an unreviewed public schema. It does not select a framework, datastore, broker or hosting model, and it does not replace the architecture decision, data design or implementation conventions.

## Skills

All six skills are methods. Behavior is decided once in `backend-design`; each interface method publishes it in its own medium.

| Skill | Owns | Stops at |
| --- | --- | --- |
| [backend-design](skills/backend-design/SKILL.md) | Operation meaning, authority, invariants, durable effects, idempotency | A contract and its verification needs |
| [architecture-patterns](skills/architecture-patterns/SKILL.md) | Pattern candidates, fit, cost and migration path | Service behavior or cross-service guarantees |
| [rest-api-design](skills/rest-api-design/SKILL.md) | Resources, statuses, errors, versioning, caching, OpenAPI | Framework setup |
| [graphql-design](skills/graphql-design/SKILL.md) | Types, nullability, mutations, cost limits, deprecation | Resolver code |
| [event-driven-design](skills/event-driven-design/SKILL.md) | Event meaning, schema evolution, ordering, delivery, replay | Broker installation or operations |
| [distributed-systems](skills/distributed-systems/SKILL.md) | Consistency, replication, consensus, ambiguous outcomes, multi-region recovery | Fault injection, telemetry or incident command |

A new endpoint usually runs `backend-design`, then the matching interface method. A new asynchronous flow adds `event-driven-design`, and `distributed-systems` when a cross-service guarantee is claimed.

## Optional expertise and fallback

Architecture boundaries and the accepted decision belong to the project's design work; this package supplies backend forces and costs. Stored representation and schema evolution belong to data design, and engine mechanics to a database package when one is installed. A stack package owns implementation. Without these, the agent uses project evidence and primary protocol sources. A conflict between an operation invariant and the data contract reopens the data contract.

## Boundaries

Design-only work stops at a contract and its verification needs. These skills do not grant authority to implement, migrate, publish a schema or deploy. Design records live in the project's existing artifact homes.

## Authority and optional tools

The package declares no MCP servers, runtime dependencies or external services.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit `skills/*/SKILL.md` and their `references/`; each skill's `Sources and fit` section records provenance. Recheck dated sources before changing normative protocol claims.
