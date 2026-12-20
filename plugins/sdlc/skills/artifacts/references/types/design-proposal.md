# Design proposal: options, linked artifacts and the decision

A design proposal records a consequential design choice before implementation: the question, the constraints, at least three materially different options, the linked design artifacts that let a reviewer judge them, the trade-offs, the seam decisions and the recommendation. It is not an implementation plan, does not claim implemented behavior, and does not replace the design specification or the software design description views it links.

| Field | Value |
| --- | --- |
| Set | Supporting record (decision support) |
| Standard | None; this reference is the shape |
| Answers | Which option should we take for this consequential choice, and why? |
| Absorbs | Option comparison, seam decisions, recommendation and decision block |
| Default home | The ECR solution-design section; an [RFC](rfc.md) or a linked design record when the audience or views justify it |
| Status | proposed, accepted, rejected, superseded |
| Written by | `design` |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md). Read [software types](../software-types.md) for the affected component types.

## Reader questions

A reviewer, implementer or future maintainer must be able to answer:

1. What decision is being made, and what constraints bound it?
2. Which components and software types are affected, and which are not?
3. Which materially different options were considered, and from which perspectives?
4. What linked artifact lets me judge each option's behavior?
5. What does each option optimize, sacrifice and do under failure or denial?
6. When several components meet, what has been decided at the seam?
7. Which option is recommended, who decides, and when should the decision be revisited?
8. What evidence exists, and what remains unknown?

## Contract

```markdown
# <Decision title>

## Question and constraints
The decision, the accepted outcome, the constraints, the current state or
"greenfield; no implementation exists", and the authority source.

## Affected software types
Per component: type, status (designed / not affected / undecided), and the
reason. Include the seam when more than one type is involved.

## Options
At least three materially different options when the choice is consequential.
For each: name, perspective or lens, what it optimizes, what it sacrifices.

## Linked design artifacts
One or more linked artifacts per option, at comparable fidelity, sufficient to
judge the option for its software type. Link the design specification, data model, C4 view,
sequence view, state machine, compatibility matrix or evaluation plan.

## Tradeoffs and failure behavior
How each option behaves under error, denial, concurrency, migration,
recovery, cost or other relevant failure. State the evidence and its limits.

## Seam decisions
When several types meet: error and denial mapping, loading/empty distinctions,
pagination, auth/tenant boundaries, retry/idempotency, versioning and
compatibility. Decide once and reference it from each type section.

## Recommendation and decision
Recommended option, why, who accepts it, status, accepted/rejected
alternatives, revisit trigger and owner.

## Evidence and open questions
What was inspected or probed, at which revision or target, and what remains
unknown or undecided.

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

End the proposal with a compact decision block that can be carried into an ADR or RFC:

```markdown
Decision:
Options considered:
Chosen because:
Rejected because:
Accepted/delegated by:
Status: proposed | accepted | rejected | superseded
Revisit if:
```

### Status

Use proposed, accepted, rejected and superseded. A proposal may be proposed while the surrounding implementation does not exist. A proposed option is not an accepted design, and an accepted design is not implemented behavior. An accepted proposal needs a decision owner. A proposal can be accepted while implementation is blocked; say so.

### Materialization

Use the lightest form that meets the sufficiency floor:

| Form | When |
| --- | --- |
| ECR solution-design section | A normal change; the proposal fits in the change record |
| RFC | The proposal needs its own audience or decision process |
| Linked design record | The linked artifacts, review or audience justify a separate document |

If a linked design record or RFC is used, the ECR summarizes the decision and links the authority. Do not duplicate the full proposal in both.

### Linked artifacts by software type

A linked artifact is sufficient when a reviewer can judge the option's behavior for the active type. It is an artifact with its own type reference, not the design decision itself. [Software types](../software-types.md) lists the typical linked artifacts per component type. Use the [data model](data-model.md) when a data model becomes durable system knowledge, and the [software design description](sdd.md) when C4 or sequence views do. Use the [diagram lifecycle](../diagram-lifecycle.md) to keep current and proposed views distinct.

## Write it well

**When to use one.** Use a design proposal when the choice is consequential:

- a new product, substantial redesign or greenfield component;
- navigation, information architecture or a core interaction model;
- an architecture boundary, ownership, state or consistency choice;
- a security, privacy or trust boundary;
- a migration, compatibility or rollout strategy;
- a provider, platform or build-versus-buy choice;
- a decision that is expensive to reverse;
- a change that touches more than one software type.

Do not require one for a routine local fix, a token or copy change, an obvious defect repair or a change with one evident solution. There, one recommended change with a short rationale is proportionate. A small greenfield component is not automatically a three-option decision. Storage, identity, failure behavior, compatibility, an expensive-to-reverse interface or a real trade-off can qualify, even in a CLI; a cosmetic variation does not. For a low-risk slice, a short decision with one linked artifact and a stated rationale is enough.

**Structure and quality:**

- State the decision first; the history follows.
- Make options differ in responsibility, behavior, ownership or failure, not in color, wording or implementation detail.
- Represent options at comparable fidelity.
- Link the design specification, C4, sequence or state model rather than describing it twice.
- Explain what each option makes easier and harder, and record why each rejected option lost.
- Decide the seam once, not in each component section.
- State unaffected types explicitly instead of omitting them.
- Keep the proposal open long enough to be challenged, then record the accepted decision.

**Relationships.** The ECR owns the change and usually holds the proposal. An [RFC](rfc.md) carries it when it needs its own audience. An [ADR](adr.md) keeps the accepted choice when it must outlive the change. The [design specification](design-spec.md), [data model](data-model.md) and [software design description](sdd.md) views are the linked evidence, not the decision.

**Common failures:**

- three color, spacing or copy variants presented as options;
- options that differ only in implementation detail, not in responsibility or behavior;
- a recommendation without alternatives or trade-offs;
- no linked artifact, or one that does not let the reviewer judge the question;
- hiding failure, migration or operational cost;
- two type-specific proposals that duplicate the same seam;
- "accepted" with no decision owner;
- a proposal that silently omits an affected type;
- a proposal that claims implementation.

If the proposal only lists preferences, or presents three variations of one direction, it is not a design proposal.

## Readiness checks

Read the proposal as a reviewer and an implementer who were not in the conversation:

- Are the decision and its constraints clear?
- Are at least three options materially different, not cosmetic variants, for a consequential choice?
- Are the options represented at comparable fidelity?
- Does each option have a linked artifact a reviewer can judge?
- Are the failure, denial, migration or recovery consequences stated honestly?
- Is the seam decided once when several types meet?
- Are unaffected types stated, not silently omitted?
- Is the recommendation explicit, with an owner and a revisit trigger?
- Can a reader tell an accepted design from a proposal?

## Handoff

The implementation consumer needs the decision, affected software types, options and rejected alternatives, linked design artifacts, the seam, what may start and what must wait, and the open questions. See [handoff](../../../system/references/handoff.md).

## Example

A compact decision for a low-risk greenfield CLI:

```markdown
Decision: store notes in one JSON document with read-modify-write and atomic replace.
Options considered: one JSON document; append-only journal; one file per note.
Chosen because: one consistency point and readable data for a small personal CLI.
Rejected because: the journal needs replay order; per-note files add an allocator.
Linked artifact: command and record-shape sketch; no UI specification applies.
Seam: `NOTES_DATA` overrides `~/.notes.json`; a corrupt file is refused, not rewritten.
Accepted/delegated by: feature author.
Status: accepted
Revisit if: concurrent writers or thousands of notes become a requirement.
```

A boundary-changing architecture choice still needs the full option set and linked artifacts.
