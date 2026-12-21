# API specification: the contract consumers rely on

The API specification describes an interface that other code depends on: an HTTP API, an event or message channel, a GraphQL schema or an MCP server. It pairs prose that explains meaning with the machine-readable form that tools validate. It is not the software design description, which explains how the system implements the interface, and it is not the SRS, which states at summary level which interfaces the product must provide.

| Field | Value |
| --- | --- |
| Set | Standing document |
| Standard | OpenAPI for HTTP, AsyncAPI for events and messaging, GraphQL SDL for GraphQL, the MCP tool and resource schema for MCP servers; prose alongside the machine-readable form |
| Answers | What contract do consumers rely on? |
| Absorbs | Operation semantics, authentication and permissions per operation, error catalogue, idempotency, pagination, rate limits, versioning and deprecation policy, compatibility promise, examples |
| Default home | Application repository: the machine-readable contract beside the code, and the prose in `docs/api/` |
| Status | `proposed`, then `accepted`; each operation or version may be marked `deprecated` |
| Written by | `design`; the change that alters the contract updates it |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A consumer or implementer who was not in the conversation must be able to answer:

1. Who consumes this interface, and what do they use it for?
2. What does each operation do, including its side effects and preconditions?
3. Who may call each operation, and how is the caller authenticated?
4. Which errors can occur, what does each mean, and what should the caller do?
5. Is an operation safe to retry, and how are duplicates handled?
6. How are large results paged, and what rate limits apply?
7. What is the compatibility promise, how are versions numbered, and how is a deprecation announced?
8. Where is the machine-readable source, and does it match the prose?

## Contract

```markdown
# <Interface name> API specification

- **Status:** proposed | accepted
- **Version:**
- **Owner:**
- **Machine-readable source:** <path to openapi.yaml, asyncapi.yaml, schema.graphql or MCP schema>

## Consumers
Who calls the interface, for which purpose, and through which client.

## Conventions
Base URL or channel, media types, authentication scheme, identifiers, time and money formats.

## Operations
For each operation: purpose, inputs, outputs, side effects, preconditions, required permission, idempotency, and the errors it can return.

## Errors
Error format and catalogue: code, meaning, whether retrying can help, and what the caller should do.

## Idempotency and concurrency
Which operations are safe to retry, the idempotency key or version mechanism, and conflict behavior.

## Pagination and limits
Paging scheme, maximum page size, rate limits and quota responses.

## Versioning, compatibility and deprecation
What counts as a breaking change, the compatibility promise, the version scheme, and the deprecation notice period and channel.

## Examples
A request and response, or a message, for the main operations and at least one error.

## Links
SRS interface requirements, security and privacy design, software design description sections and ADRs.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

The machine-readable source is authoritative for structure (paths, fields, types). The prose is authoritative for meaning (semantics, permissions, retry guidance). When they disagree, the specification is not ready.

## Write it well

- **Semantics, not just endpoints.** For each operation say what it changes, what must be true before it runs and what the caller can rely on afterwards. A list of paths and methods tells a consumer how to call the API but not what it means.
- **Permissions per operation.** Name the scope, role or ownership rule each operation requires and the result of a denied call. Link the identity and permissions section of the [security and privacy design](security-and-privacy.md) rather than restating the model.
- **Errors as a catalogue.** Give each error a stable code, its meaning and whether retrying can help. Use one format across operations, such as RFC 9457 problem details for HTTP.
- **Retries.** State which operations are idempotent and how a client makes an unsafe one safe to retry, for example with an idempotency key.
- **Compatibility.** Write down what may change without notice (adding optional fields) and what counts as breaking (removing fields, changing meaning, tightening validation). State how long a deprecated operation keeps working.
- **Match the protocol's standard.** Use OpenAPI for HTTP, AsyncAPI for events, GraphQL SDL for GraphQL and the MCP schema for tools and resources. Generate reference pages from the source where the project already does; keep the prose for what the schema cannot say.
- **Keep it beside the code.** Store the machine-readable contract where the build or contract tests can read it, so drift fails a check.
- **Internal interfaces.** Write one for an internal interface only when another team, service or agent depends on it independently. A function call inside one module needs no specification.

Common failures:

- An API listed only by endpoint, with no semantics, errors or authentication.
- Prose and schema that disagree, or a schema that no build or test reads.
- Errors returned as free text with no stable code.
- No statement of compatibility, so every change is treated as safe or every change as breaking.
- Permissions described for the API as a whole rather than per operation.

## Readiness checks

- Is the API described beyond its endpoint list, with semantics, errors and authentication for each operation?
- Does each operation name its required permission and the result of a denied call?
- Does the error catalogue give a stable code, meaning and retry guidance for each error?
- Are idempotency, pagination and rate limits stated where they apply?
- Is there a compatibility promise, a version scheme and a deprecation policy?
- Does the machine-readable source exist at the stated path, and does it validate?
- Do the prose and the machine-readable source agree?
- Are there examples for the main operations and at least one error?
- Do the operations trace to SRS interface requirements?

## Handoff

`implement` builds against the accepted contract and adds contract tests. `test` uses it for the contract level of the [test plan](test-plan.md). Consumers need the version, the compatibility promise and the deprecation channel. A change that alters the contract updates this document and records a breaking change in the [release note](release-note.md). The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).

## Example

> **Create booking.** `POST /v1/bookings` reserves a free slot for the signed-in client. Requires scope `bookings:write`; a client may book only for themselves (403 `booking.forbidden` otherwise). The call is idempotent per `Idempotency-Key` header for 24 hours: a repeat with the same key returns the original booking. If the slot was taken, the call returns 409 `booking.slot_taken`; retrying will not help, so the client should reload availability. Covers FR-booking-001.
>
> ```yaml
> paths:
>   /v1/bookings:
>     post:
>       operationId: createBooking
>       security: [{ oauth2: [bookings:write] }]
>       parameters:
>         - { name: Idempotency-Key, in: header, required: true, schema: { type: string } }
>       requestBody:
>         content:
>           application/json:
>             schema: { $ref: '#/components/schemas/BookingRequest' }
>       responses:
>         '201': { $ref: '#/components/responses/Booking' }
>         '403': { $ref: '#/components/responses/Problem' }
>         '409': { $ref: '#/components/responses/Problem' }
> ```
