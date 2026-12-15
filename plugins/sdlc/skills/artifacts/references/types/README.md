# Artifact type references

Each file in this directory is the one reference for an artifact type. It holds the type's contract, its writing guide and an example, so a writer reads one file. The [catalog](../catalog.md) lists every type with its set, plane and reference; read it to choose the type. Then read the type's reference, apply the [artifact quality bar](../quality-bar.md) and resolve the home with [artifact homes](../homes.md).

## What a reference holds

| Part | Question | Status |
| --- | --- | --- |
| Field table | Which set is it in, which standard does it follow, which question does it answer, what does it absorb, where does it live, which states can it take and which activity writes it? The registry's `written_by` owns the writers, and the `Written by` row must name each of them. | Normative |
| Reader questions and contract | What must the artifact contain and what may it claim? | Normative |
| Handoff | What does the next phase need from it? The phase matrix is in [handoff](../../../system/references/handoff.md). | Normative |
| Write it well | How do I structure it, when do I create one and what goes wrong? | Guidance |
| Readiness checks | Can the owning activity accept it or hand it on? | Guidance the owning activity applies |
| Example | What does a good one look like? | Guidance |

[TEMPLATE.md](TEMPLATE.md) is the shape. `python scripts/artifact_registry.py --check` checks that every reference has the field table and the required sections, and that the registry and the directory agree.

## One reference per artifact type

There is one reference per artifact **type**, not one per software type or per tool. A software type changes which sections and evidence an artifact needs; it does not create a parallel reference. The exception is validation evidence, where each software type's evidence is a different artifact: a [prototype](prototype.md), a [contract probe](contract-probe.md), an [evaluation set](evaluation-set.md) or [usage examples](usage-examples.md). Read [software types](../software-types.md) for the four supported types. Create a new type only when the reader, authority, lifecycle or home differs. A topic such as a permission model or an ontology is a section of a standard type, not a new type.

A reference may keep a companion for a long technique, named `<type>-<topic>.md` and linked from the reference with a reading trigger:

- [sdd-current-state-mapping.md](sdd-current-state-mapping.md): discover and trace the current system for the software design description.
- [runbook-procedures.md](runbook-procedures.md): procedure template and decision branches for runbooks.
- [repository-readme-open-source.md](repository-readme-open-source.md): patterns from public open-source READMEs.

## Naming notes

- File names match the registry type: `prd.md` is the product requirements document, `adr.md` covers architecture and product decision records, `sdd.md` is the software design description (formerly the architecture set), and `design-spec.md` is the UX/UI design specification.
- The repository README reference is `repository-readme.md` to avoid a case-insensitive collision with this index.
- The [design proposal](design-proposal.md) may live in the ECR solution-design section, an RFC or a linked design record. The reference governs the content wherever it lives; it does not require a separate file for every change.
