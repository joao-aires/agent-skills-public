---
name: backend-conventions
description: >-
  Method for Python/FastAPI backend implementation: SQLAlchemy, Alembic, persistence, auth,
  API contracts, jobs and optional AI or FastMCP, within established project constraints.
  Applies when a Python/FastAPI service is built, extended or reviewed, or the work touches
  its endpoints, migrations, transactions, integrations or verification.
metadata:
  kind: method
  domain: backend
  phase: cross-phase
  scope: stack-specific
  invocation: both
  stack: Python, FastAPI, SQLAlchemy, Alembic, PostgreSQL
user-invocable: false
---

# Backend conventions

## Establish the system's shape

Read the request, `AGENTS.md`, architecture and existing code. Accept reference repositories, API examples, schemas, architecture decisions or platform constraints. Extract applicable boundaries and behaviors rather than copying an entire system. Preserve accepted choices; record meaningful deviations in existing architecture/project notes without requiring a new profile format.

For new services, prefer a supported Python, uv with a committed lockfile, FastAPI/Uvicorn, Pydantic v2 and settings, SQLAlchemy 2, Alembic, PostgreSQL, Ruff, pytest and HTTPX.

- Match installed APIs and dependency versions.
- Upstream tooling suggestions are defaults for compatible new projects, not permission to replace an existing type checker, hook runner, package manager or application layout.
- Use async end-to-end where suitable drivers and concurrency needs justify it; an intentional synchronous stack is valid.
- Do not run blocking I/O inside async handlers or mistake async/thread pools for a CPU scaling strategy.

| System type | Starting approach |
| --- | --- |
| Application API | One deployable service with clear domain boundaries; add services only for an actual independent responsibility. |
| Durable background work | Worker/queue when work must survive process loss; define status, retries, cancellation and recovery according to the task. |
| Event-driven integration | Idempotent consumers and explicit delivery assumptions; use an outbox when database changes and delivery intent must be atomic. Do not promise exactly-once delivery. |
| AI or MCP interface | Narrow authorized adapters over application services; introduce a framework only for capabilities the system needs. |

## Apply the service contract

Use the service-contract and architecture connections under [Composition](#composition) for actor authority, invariants, state/failure, transaction and consumer contracts before substantive implementation, and for consequential boundary decisions. Without them, establish the affected behavior, ownership, failure semantics and observable acceptance in existing notes before coding. A local fix needs no new design ceremony.

Map each part of the accepted behavior to its implementation owner. FastAPI handles the HTTP-facing input, response and dependency boundaries; application behavior decides the operation; SQLAlchemy sessions and migrations implement the selected data contract. Keep the substantive operation reusable by endpoints, jobs and tools that must obey the same rules, without forcing every function into a service/repository layer.

Make transaction and resource ownership visible in that flow. The caller should be able to tell when a session is available, which operation commits, and what happens when an exception interrupts it. Keep the affected endpoints, jobs, tools and consumers accounted for; do not redefine behavior separately in each handler.

## Organize behavior and contracts

### Application structure and lifecycle

Keep application code, migrations, tests and runtime configuration within the application's boundary.

- Group routes, schemas, behavior and persistence by domain where useful.
- Share genuinely cross-cutting auth, database and configuration concerns.
- Routes translate HTTP and delegate substantive behavior; services/repositories exist for real responsibilities, not a layer quota.
- Inject authentication, sessions and integrations.
- Manage shared clients through lifespan and close them cleanly.
- Validate configuration at startup, inject secrets through the deployment environment, and provide proportionate health/readiness checks with graceful shutdown.

### Public schemas and HTTP contracts

Separate public input/output schemas from ORM models.

- Allowlist mutable fields; never mass-assign ownership, roles or internal state.
- Publish coherent OpenAPI with stable operation IDs and generate frontend types where useful.
- Use resource-oriented URLs, correct HTTP status semantics, bounded pagination and allowlisted filters/sorts.
- Return predictable errors and useful field validation; retain FastAPI's validation shape unless deliberately mapping a documented alternative.
- Include correlation IDs without leaking internals.

Use timezone-aware UTC timestamps at persistence boundaries, explicit units, and Decimal or integer minor units for money. Version APIs at actual compatibility boundaries rather than reflexively versioning every route.

## Treat identity and authority as separate concerns

Reuse the established identity provider or maintained library.

- For new externally authenticated applications, prefer OIDC authorization code with PKCE and an appropriate server/session boundary.
- Choose secure cookies/BFF or bearer tokens for the actual client; do not invent an identity system by default.
- Cookies need HttpOnly, Secure and deliberate SameSite settings, plus CSRF protection for authenticated mutations.
- Restrict CORS; CORS is not CSRF protection.
- Avoid long-lived browser tokens in local storage.

For each selected credential mechanism:

| Mechanism | Implementation checks |
| --- | --- |
| Tokens | Validate signature with an explicit algorithm allowlist, trusted issuer/key source, audience and expiry; define required session/token revocation. PyJWT handles tokens, not the whole identity lifecycle. |
| Local passwords, when needed | Use Argon2 through a maintained implementation such as pwdlib, with verification/recovery and abuse controls. |

Derive identity and verified tenant membership from authentication.

- Enforce ownership/permissions on reads, lists, writes, jobs, exports and tool calls.
- Never trust caller-supplied owner/tenant fields alone.
- Evaluate authority at each resource boundary; access to a parent or saved view need not grant access to the records it references.
- Apply a consistent 403/404 policy without leaking resource existence.
- Prompts, hidden UI controls and object IDs do not grant authority.

## Make persistence and migrations intentional

Preserve suitable existing database choices. For new persistence needs:

| Store | Applicability and contract |
| --- | --- |
| PostgreSQL | Preferred for shared relational production data. |
| SQLite | Appropriate local/single-writer contexts. |
| Redis | A real cache, queue or coordination need, with expiry and ownership semantics. |
| Object storage | Uploads with explicit size, type and access limits. |
| Another database | Workload or platform requirements justify the choice. |

Give each request, job or concurrent task its own session; never share an AsyncSession across concurrent tasks or keep a global mutable session. Treat the session as the unit through which that operation reads and changes data, with a lifetime that its owner closes reliably.

Let the business operation decide when related changes commit together. A helper that commits midway can leave a partial result when later work fails, so helpers should participate in the caller's transaction unless a separate durable step is intentional. Test that failure leaves the intended state, not just that an exception is raised.

Load and serialize the data needed for the response while the session is available. Make relationship loading deliberate so response serialization does not unexpectedly trigger database I/O or a query per row. Inspect query behavior when the returned collection grows.

Enforce uniqueness and invariants with database constraints. Handle races through conditional updates, appropriate locking or isolation, not check-then-insert alone.

## Evolve production data safely

Review generated migrations against existing data, consumers, active writers and overlapping application versions. The operation owns compatibility and invariants; database constraints must be satisfied by defensible data rather than fabricated mappings. Run migrations once through controlled delivery, separate from replica startup.

For production schema changes/backfills, read [production data evolution](references/production-data-evolution.md). Establish compatible stages, bounded/resumable execution, independent data verification and a usable recovery route before dependent deployment. Application rollback, data repair and backup restoration have different consequences.

## Bound integrations and concurrency

Set explicit timeouts, payload limits and cancellation behavior.

- Retry with bounded backoff only when operations are safe/idempotent; verify and deduplicate webhooks.
- Restrict user-configurable fetch/webhook destinations to prevent SSRF, and bound upload access and resource consumption.
- Budget database pools across all replicas/workers with reserved headroom, bound queue/concurrent work and apply backpressure.
- Investigate tail latency, query plans and slow dependencies before increasing workers.
- Keep slow external calls outside long transactions; remote calls and database commits are not automatically atomic.
- FastAPI BackgroundTasks suits best-effort work, not critical durable delivery.

## Implement durable work in the selected runtime

Use the service-contract connection for durable intent, ownership, idempotency, cancellation and recovery. Persist the accepted operation and progress through the chosen database/worker mechanism; database constraints and supported provider keys protect repeated effects across restarts. FastAPI BackgroundTasks is suitable for best-effort work, not delivery that must survive process loss.

Choose a queue or workflow framework only for an actual durability/concurrency requirement. Verify the configured runtime's acknowledgment, retry and shutdown behavior, including ambiguous remote effects and stale workers. Keep exhausted work observable with an authorized replay/reconciliation route. Technical runtime success does not establish the business outcome.

## AI and MCP interfaces

For AI, begin with a direct provider adapter if sufficient. Use LangChain/LangGraph or Google ADK when orchestration requires it, without installing both by default. Pair with the AI connection under [Composition](#composition).

At the application boundary:

- Enforce authorization outside prompts and constrain tool authority.
- Validate structured outputs before using them.
- Bound tokens, audio size/duration, time and retries.
- Separate deterministic fixtures from live-provider evaluations and include failure/fallback behavior.

Gemini can support experiments, but verify current model availability, quotas and pricing rather than assuming every LLM/STT path is free.

For an accepted Python MCP interface, use the chosen version-compatible SDK, using the MCP protocol connection under [Composition](#composition). Without it, verify actual first-party SDK contracts and exercise discovery, denied access and lifecycle cleanup directly. Reuse authorized application services and transaction boundaries; an MCP adapter must not bypass them.

## Deploy FastAPI deliberately

Choose worker processes and replicas from measured concurrency, CPU work and memory; account for each process's clients/pools and large in-memory state. Budget connections across API workers, background workers, rollout surge and migrations. Do not share live pooled connections across process forks; initialize/dispose them through the runtime's supported lifecycle. Keep blocking I/O out of async paths and bound external/pool waits.

Test the built runtime's actual entrypoint and configuration, without development reload.

- Configure trusted proxy/forwarded headers, request limits and TLS termination for the real hosting boundary.
- Keep startup validation separate from the once-only migration job.
- Make readiness reflect ability to serve and liveness avoid restart loops caused solely by a dependency outage.
- During shutdown stop admission, drain bounded in-flight work, close clients and let durable jobs recover according to their delivery contract.
- Verify these behaviors in the target platform; a local startup check alone does not prove a rollout.

## Verify observable behavior

Test domain behavior, API contracts, cross-user/tenant denial, transaction rollback, races/idempotency where relevant and migrations against the chosen database.

- SQLite tests do not establish PostgreSQL behavior.
- Isolate fixtures and exercise lifespan/startup when affected.
- Useful checks include reopening persisted data, rejecting unauthorized parent/child access, rolling back partial writes and ensuring duplicate jobs do not duplicate outcomes.

Use the verification, security and operations connections under [Composition](#composition) for end-to-end tests, delivery, recovery, capacity and cost. Keep secrets and sensitive data out of logs, while retaining useful correlation diagnostics. Report actual checks and remaining gaps without treating a passing suite as production readiness.

Routine decisions are inline here. Use bundled modern-python for Python tooling and the AI plugin's MCP/framework skills when those interfaces are needed. Consult [sources and exceptions](references/sources-and-exceptions.md) for unfamiliar auth, driver, migration or platform details; verify current APIs when versions matter.

## Verify the selected interface implementation

Use the service-contract connection for supported consumers and compatibility decisions. Preserve stable operation/event identities, update typed clients deliberately and exercise the relevant old/new combinations and retained events. FastAPI OpenAPI and generated types support contract checks; they do not prove semantic compatibility.

Use provider validation against OpenAPI plus representative consumer/producer examples and behavior checks. For independently deployed consumers, consumer-driven contracts can help; Pact is optional, and a single application need not acquire a broker or contract-testing platform.

Keep the evidence aligned with supported usage:

- Use fixtures that represent real consumers and remain aligned with provider verification.
- Test relevant old/new combinations and retained queued events where applicable.
- Document intentional breaks and migration/deprecation scope before removing support.

## Composition

- **Discipline.** For service contracts (authority, invariants, durable work, consumers and compatibility), architecture boundaries, AI contracts and evaluation, MCP protocol implementation and end-to-end verification, use installed backend design, software architecture, AI development and verification expertise when it is available.
- **Operations platform.** For delivery, recovery, capacity and cost, use installed release and operations expertise when it is available.
- **Security and privacy.** For identity, secrets and sensitive data in the service, use installed security and privacy expertise when it is available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
