---
name: technical-writing
description: >-
  Method for technical writing: reader fit, explanation, structure, examples and presentation
  across product and engineering documents such as PRDs, requirements, architecture,
  decisions, guides and runbooks. Applies when a document is drafted or revised, its reader or
  purpose is unclear, or someone asks to make documentation clearer or shorter.
metadata:
  kind: method
  domain: documentation
  phase: cross-phase
  scope: generic
  invocation: both
user-invocable: true
---

# Write useful project documentation

Help the intended reader understand, decide or act correctly. This is a cross-type writing-craft skill: it owns reader fit, explanation, structure, examples, precision, navigation and presentation. It does not own artifact content contracts, authority, status or placement.

The artifact contract states what the document must contain and for whom; the project artifact home map states where it lives. Use artifact and project conventions expertise for those decisions. This skill teaches how to make the required content understandable. Readability and navigation support the outcome; brevity or scanability alone does not establish quality. Preserve the project's vocabulary, language, document responsibilities and accepted decisions. A writing request does not authorize changing the product, restructuring folders or implementing a proposal.

## Reading path

| Need | Read |
| --- | --- |
| Recognize a document type and its first section | [Document types](references/document-types.md) |
| Choose tables, lists, steps, prose, diagrams or disclosure | [Formatting and layout](references/formatting-and-layout.md) |
| Make a concept understandable inside a document | [Concept explanation](references/concept-explanation.md) |
| Review the finished document before handoff | [Review rubric](references/review-rubric.md) |
| Apply the sentence-level pass to any prose | [Prose review](references/prose-review.md) |
| Structure skills, repository instructions or other agent guidance | [Structured instructions](references/structured-instructions.md) |

The references describe cross-type craft. The artifact contract and its guide still decide required content, status, evidence and home.

## Craft and artifact requirements

Do not centralize every document requirement here. Separate the layers:

| Layer | Examples | Owner |
| --- | --- | --- |
| Functional artifact requirements | Purpose, authority, required sections, status, evidence, relations, update rules | Artifact contract + domain method |
| Shared non-functional floor | Self-contained context, readable structure, resolvable links, render fidelity, one authority | Artifact quality bar |
| Writing craft | Reader modeling, explanation, examples, precision, tone, navigation | This skill |
| Artifact-specific non-functional parameters | ADR conciseness and immutability; runbook scannability under pressure; PRD evidence-based persuasion; architecture-view precision | Contract parameters + domain method |

Apply the craft to the artifact's audience and purpose. A runbook, a PRD, an ADR and an architecture view need different structure and tone, even when the underlying writing principles are shared.

## Establish purpose and sufficient context

Identify the reader, what they already know and what they need from this document. Use existing context instead of repeating settled interviews. Ask only about gaps that affect meaning or correctness; do not require an outline approval for routine authorized revisions.

Choose the dominant purpose using Diátaxis where it helps:

| Purpose | Reader needs | Writing emphasis |
| --- | --- | --- |
| Tutorial | Learn through a bounded exercise | Prerequisites, guided progress and a visible result |
| How-to / runbook | Complete a specific task | Ordered actions, verification, failure handling and recovery |
| Reference | Look up precise facts | Consistent terminology, contracts, units, defaults and exceptions |
| Explanation | Understand how and why | Mental model, relationships, rationale, consequences and examples |

PRDs, design proposals and decision records also need their own product/decision conventions. Do not force them into a four-folder taxonomy. An architecture overview usually explains the system and links detailed reference and operational instructions.

Open with the subject, useful scope and relevant status. Supply the background a new reader needs without reproducing another document. Define unfamiliar acronyms and domain distinctions before relying on them. Keep editorial dates separate from implementation reviews.

## Explain the subject, not just its inventory

Build from the reader's question to the answer. For systems, connect responsibilities, data flow, ownership and failure boundaries. Explain why a distinction matters and what follows from it; a component list alone rarely teaches the design. Read [concept explanation](references/concept-explanation.md) when the document must build a mental model rather than report facts.

For consequential choices, explain how the decision follows from the situation. Identify the constraint, compare the relevant alternative, and describe what the recommendation makes easier or harder. Keep enough of that reasoning for a reader to recognize when the recommendation would change. If historical rationale is unknown, mark the gap or link the decision record; do not invent it. Requirements describe the needed outcome and observable acceptance, not merely preferred technology.

When writing instructions, explain the work behind abstract labels. Tell the reader what to inspect, how to interpret what they find, and how that interpretation changes the next action. Define an unfamiliar term at the point it becomes necessary, retaining precise domain language once its meaning is clear. Add depth where it resolves a real decision; repeating a list of concerns in longer sentences does not teach a method.

Include a small concrete example when an abstract rule is easy to misread. State the starting condition, action and resulting state. Examples illustrate rules; they do not establish new requirements or imply unavailable capabilities. Use synthetic data. Keep runnable examples complete enough for their stated purpose, identify placeholders and prerequisites, and report whether execution was actually verified.

## Make the text coherent and easy to navigate

Use descriptive sentence-case headings for independently useful topics, with a short contents list when it helps a long reference. Group related detail and build concepts in a logical order. Avoid a heading per sentence, fixed section counts or lists that break causal reasoning.

Lead a paragraph with its point, then develop the explanation. Split when the subject changes; do not remove necessary context to meet a word limit. Name the actor and action, use familiar language, and retain precise domain terms. Avoid unexplained shorthand, vague pronouns, decorative emphasis and unsupported adjectives such as “secure” or “seamless”.

Choose presentation from the meaning:

- Use bullets for parallel facts, with conditions and exceptions attached to their rule.
- Use numbers for dependent steps; numbering should not invent an execution order.
- Use compact tables for alternatives compared on consistent dimensions.
- Use diagrams for relationships or sequences that prose alone obscures. Explain their meaning and provide a text equivalent where needed.

Link with descriptive labels. Never rely solely on colour or visual layout to convey a boundary. Read [formatting and layout](references/formatting-and-layout.md) for the tradeoffs, accessibility checks, disclosure patterns and the repository Markdown file conventions. When writing or restructuring skills and repository instructions, read [structured instructions](references/structured-instructions.md) for conditional guidance, examples and a meaning-preservation review. Keep paragraphs where they explain context or causality; a skill does not need every presentation format.

## Preserve precision and trust

Keep identifiers, units, quantities, conditions, negative cases and source links exact. Distinguish facts, interpretation, assumptions, proposals, approvals and verified results. Configuration is not deployment evidence, a draft is not a committed write, and reformatting is not a new implementation audit.

For existing docs, compare against source material before and after rewriting. Resolve contradictions against the authoritative contract/code within scope, or identify an unresolved discrepancy; do not smooth it over. Leave generated blocks intact unless updating their generator is authorized. Avoid duplicating a canonical schema or requirements baseline.

For operational instructions, preserve safety prerequisites, expected results and recovery limits beside the affected action. Keep secrets and sensitive payloads out of examples. Do not invent targets, owners or supplier/legal assurances to make a document appear complete.

## Review usefulness, not just formatting

Check a few realistic reader questions against the finished document: can a new contributor explain the main flow and authority boundary, can a decision-maker understand the choice and open conditions, or can an operator perform and verify the task? Review for missing prerequisites, undefined terms, ambiguous references, contradictions and misleading examples. Fix substantive gaps before polishing headings.

Use the [review rubric](references/review-rubric.md) for a proportionate pass over reader questions, structure, style, content, evidence, links and accessibility. Run the [prose review](references/prose-review.md) for the sentence-level pass before the document-level rubric. The rubric is craft review; it does not replace the artifact contract, cross-artifact assurance or code review.

A manual reader-question review is sufficient for ordinary edits. A fresh reader or authorized independent agent can help for consequential documents; do not claim independent testing when only the author reviewed it. Use proportionate link, example, schema and command checks. Packaging and Markdown checks do not establish comprehension or factual correctness.

Apply `humanizer` for natural wording when available, preserving necessary explanation and useful structure. Report which documents changed and any unresolved evidence gaps; do not manufacture a complete rewrite of unrelated or historical material.

## Sources and fit

This is original project-writing guidance informed by [Diátaxis](https://diataxis.fr/), [Google's audience guidance](https://developers.google.com/tech-writing/one/audience), [document guidance](https://developers.google.com/tech-writing/one/documents) and the [Google developer documentation style guide](https://developers.google.com/style/highlights), with [Write the Docs documentation principles](https://www.writethedocs.org/guide/writing/docs-principles/) for skimmable structure and current examples. Reviewed skills: [Anthropic doc-coauthoring](https://github.com/anthropics/skills/blob/dbd4588f9e1033efb41dad4bef2f7947c8993d44/skills/doc-coauthoring/SKILL.md) for context and reader review, and [GitHub documentation-writer](https://github.com/github/awesome-copilot/blob/8bc0f5715b2ddc7901a62fddf144ded30d56de8b/skills/documentation-writer/SKILL.md) for purpose, accuracy and consistency. Their mandatory collaboration/approval workflows are not imported. Source evaluation is in the repository's maintainer reference.

## Composition

- **Discipline.** For the artifact contract, its home and the repository's documentation conventions, use installed artifact and project conventions expertise when they are available.

Without installed expertise, use project evidence and primary sources, and keep the calling activity's outcome, acceptance and stopping point.
