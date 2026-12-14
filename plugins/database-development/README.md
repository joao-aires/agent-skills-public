# Database development plugin: engine-independent data contracts and measured performance

The `database-development` plugin carries two generic database methods: designing stored data around invariants and use, and improving a workload from measured evidence. Use it when the decision is about the data itself: which facts must stay true, which representation is authoritative, how a schema change deploys safely, or where a workload spends its time. It names no engine, hosting model or migration tool.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [database-design](skills/database-design/SKILL.md) | method | Authoritative and derived data, enforceable constraints, consistency boundaries, atomic operations, lifecycle, backfills and schema evolution | A data contract, migration sequence and completion evidence |
| [database-performance](skills/database-performance/SKILL.md) | method | Bottleneck framing, workload evidence, discriminating changes, before/after correctness and cost | A supported diagnosis, chosen tradeoff and remaining uncertainty |

When it is unclear whether the contract or the query is wrong, start with `database-design`: tuning around a broken invariant hides the defect. A performance result does not by itself reopen the data contract.

## Optional expertise and fallback

Engine types, indexes, isolation, plan interpretation, pooling and backup mechanics belong to an engine package when one is installed. Without one, the agent uses the deployed version's primary documentation and project evidence, and does not invent portable syntax. Operation meaning, authority and idempotency come from service design. Choosing a storage family or changing service boundaries belongs to architecture design.

## Boundaries

- `database-performance` establishes only the exercised workload under the stated conditions. Estimated plan cost is not a measurement, and a synthetic benchmark is not a production promise.
- Backup, recovery, upgrades and production diagnosis under load need an engine or operations capability and an authorized target.

## Authority and optional tools

The package declares no MCP servers, drivers or external services. Inspecting a live database, running `EXPLAIN ANALYZE` or applying a migration needs scope from the request and access to the environment. Installing the package selects no engine and authorizes no schema or data change.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit the two `skills/*/SKILL.md` files. Update this README when the design/performance split or the engine boundary changes.
