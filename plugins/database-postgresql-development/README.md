# PostgreSQL plugin: version-aware data contracts, workload diagnosis and recovery

The `database-postgresql-development` plugin applies data and performance decisions to PostgreSQL, with the actual server version, hosting model and roles in view. Use it when the decision depends on engine behavior: row-level security, transactions and locks, plan interpretation, pooling, maintenance, backup or a major upgrade. Engine-independent invariants, ownership and schema-evolution strategy come from generic data design; this package implements them.

## Skills

| Skill | Kind | Owns | Stops at |
| --- | --- | --- | --- |
| [postgresql-development](skills/postgresql-development/SKILL.md) | method | Types, constraints, keys, row-level security, concurrent transactions, locking and schema change with the real roles | A reviewable engine contract with verification |
| [postgresql-performance](skills/postgresql-performance/SKILL.md) | method | Plans and waits, index and connection choices, maintenance pressure, before/after measurement | A supported diagnosis and measured result |
| [postgresql-operations](skills/postgresql-operations/SKILL.md) | method | Backup and restore evidence, replication health, maintenance and major upgrades | An exercised recovery or a precise unexercised gap |
| [supabase-postgres-best-practices](skills/supabase-postgres-best-practices/SKILL.md) | method (acquired) | Upstream rules for queries, connections, RLS, schema, locking and diagnostics | Candidate rules to test in this deployment |

Authority runs one way. The local methods decide. The acquired rules raise candidates and checks. The deployed version and its primary documentation settle behavior.

## Boundaries

- Application authorization is still needed when RLS is present. Operation meaning and idempotency come from service design.
- Managed-service prechecks, clones, extension allowlists and restore-based rollback are provider behavior. Verify them in the actual account and plan.
- The Supabase rules do not automatically apply to another version, extension set or hosting model.

## Authority and optional tools

The package declares no MCP servers and no database connection. Inspecting a cluster, running `EXPLAIN ANALYZE`, creating a role or restoring a backup needs scope from the request and access to the named environment. `EXPLAIN ANALYZE` executes the statement; rollback cannot undo sequence consumption or external effects.

## Upstream source

`supabase-postgres-best-practices` comes from [supabase/agent-skills](https://github.com/supabase/agent-skills) at `c9be0e9` under MIT, with its `UPSTREAM-LICENSE.txt`. [Sources and interpretation](references/sources.md) records it and the reviewed references behind the local methods.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit the local `skills/*/SKILL.md` files and `references/sources.md`. Update the acquired folder only through [upstream snapshots](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainer-reference.md#upstream-snapshots).
