# Artifact type reference template

Each artifact type has one reference. It holds the type's contract, its writing guide and an example, so a writer reads one file. Use this shape for every type reference.

````markdown
# <Type name>: <one-line purpose>

<What the artifact is, what it is not, and how it relates to its nearest neighbours. Two or three sentences.>

| Field | Value |
| --- | --- |
| Set | Standing document, change record, part of <standing document>, supporting record, operations record or validation evidence |
| Standard | <The external standard or established structure it follows, or "None; this reference is the shape"> |
| Answers | <The owner question: the one question this document exists to answer> |
| Absorbs | <Topics that are sections of this document rather than files of their own> |
| Default home | <Default location; the project's artifact home map overrides it> |
| Status | <Lifecycle states. Standing documents start `proposed` and become `accepted`.> |
| Written by | <The activity that writes it, and who updates it later; name each `written_by` skill from the registry> |

Apply the [quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## Reader questions

A <reader> must be able to answer:

1. <decision or action question>
2. <scope and authority question>
3. <content question>
4. <evidence or status question>
5. <handoff question>

## Contract

```markdown
# <Artifact title>

## <Required section>
<What it must answer.>

## Sources
One row per section above: what it rests on, such as a requirement, a standard, official documentation, research or project evidence, or "not applicable" and why.
```

## Write it well

<Structure and conventions, when to create one and when not to, its relation to other artifacts, and the common failures. Keep what a writer needs to choose well; drop generic writing advice that the quality bar already owns.>

## Readiness checks

<The checks an owner applies before marking the document accepted or handing it on. Each check is a question the reader can answer yes or no from the document.>

## Handoff

<What the next phase needs from this artifact. The phase handoff matrix lives in [handoff](../../../system/references/handoff.md).>

## Example

<A short, realistic example or excerpt.>
````

Rules:

- The field table, reader questions, `## Contract` block, status rules and `## Handoff` are normative.
- Every document ends with `## Sources`, which the [quality bar](../quality-bar.md#7-sources) adds; a contract may omit it from its template.
- `## Write it well`, `## Readiness checks` and `## Example` are guidance. Readiness checks are what an owning activity uses to accept the document.
- One reference per artifact type. Do not create a reference per software type or per tool. A topic such as a permission model or an ontology is a section of a standard type, not a new type; the [catalog](../catalog.md) routes topics to documents.
- A type may keep a companion reference for a long technique, named `<type>-<topic>.md` and linked from its type reference with a reading trigger.
- Register each type in `../artifact-registry.json` with `written_by`, `applies_to` and, when a software type needs particular sections, `type_sections`. `python scripts/artifact_registry.py --check` fails when a type reference has no entry, an entry has no reference, the `Written by` row misses a registry writer or a type section is not a contract heading.
