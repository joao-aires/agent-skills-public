# Elicit requirements: interviews and questionnaires

Use this reference in `analyze`'s elicit mode, when the need, actors, quality targets or acceptance are uncertain and must be drawn out of people. It covers two forms: a live interview grounded in the project's documents, and an asynchronous questionnaire for someone who holds knowledge the requester lacks. [requirements-engineering](../../requirements-engineering/SKILL.md) owns what makes a requirement good; this reference owns how to ask.

For an explicit stress-test of a plan or design by interview, the user can call `grill-me`. This reference applies when the interview serves requirements and its answers must land in the SRS or ECR.

## Before asking anything

- **Read first.** Read the PRD, SRS, design description, ADRs, glossary, open ECRs and the code paths involved. Every question you can answer from them is one you must not ask.
- **Facts are your job; decisions are theirs.** Look up facts in the repository, tools or documents, or hand the lookup to a delegate. Put to the person only the choices they alone can make: who may act, what must happen on failure, which target is acceptable.
- **Know where each answer lands.** Before the interview, list the requirement IDs, open `DEC-` items and glossary terms the answers will change. An answer that lands nowhere was not worth asking.

## Interview grounded in the documents

Treat the open decisions as a tree: each decision unlocks the ones that depend on it. Ask in rounds.

1. **Ask the frontier.** The frontier is every open decision whose prerequisites are settled. Ask all of it in one round, numbered, each question about one decision.
2. **Offer a recommended answer** for each question, with the evidence from the documents that supports it. A recommendation turns a blank question into a quick confirmation or a useful disagreement.
3. **Cite the document.** When a question comes from a gap or a contradiction, quote the requirement, section or decision it comes from: "SRS FR-booking-003 says a slot can be held; the design says holds expire after 10 minutes. Which is the requirement?"
4. **Record as you go.** After each round, update the requirements, `DEC-` items and glossary terms the answers settle, and mark the rest still open. Sharpen terms with [domain-modeling](../../domain-modeling/SKILL.md) when an answer exposes two meanings of one word.
5. **Recompute the frontier.** Settled answers unblock dependent questions. A question that depends on another open question waits for a later round.

The interview ends when the frontier is empty or the remaining decisions have owners and dates. Read the recorded result back and confirm it before calling the requirements ready.

## Asynchronous questionnaire

Use a questionnaire when the knowledge sits with someone who is not in the conversation: a domain expert, a compliance owner, a customer, an operator. Interview the requester only about the send, which they can always answer:

1. **Who receives it?** Their role, what they know that the requester does not, and their relationship to the work. This sets the tone and how much context to include.
2. **What must come back?** The specific decisions or facts the requester cannot settle alone. Each becomes at least one question.

Then write the questionnaire as a Markdown document in the engineering workspace, linked from the ECR or SRS section it will update:

- **Purpose.** Why it exists and the decision that depends on it.
- **From, to and use.** Who sends it, who answers it and where the answers go.
- **Context.** One paragraph, enough to answer well.
- **How to answer.** The deadline and rough effort; partial answers and "I don't know" are useful.
- **Questions by theme,** most important first, since there may be only one pass. One idea per question, an answer space under each, and a one-line reason only where the question could be misread.
- **Anything else?** A closing open question.

Writing a questionnaire does not authorize sending it. Hand it to the requester, or send it only when the request and the project policy allow contact. When answers come back, record them against the requirement IDs and decisions they settle and note who answered and when.

## Common failures

- Asking what the repository or documents already answer.
- Compound questions that get half an answer.
- Questions with no recommended answer when the evidence supports one.
- Answers left in the chat instead of the SRS, ECR or glossary.
- A questionnaire that restates the whole project instead of the gap.

## Attribution

The round-based interview and the questionnaire structure are adapted from three skills in Matt Pocock's [skills repository](https://github.com/mattpocock/skills) at commit `4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d`: the [interview primitive](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/productivity/grilling), the [interview with documents](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/engineering/grill-with-docs) and the [questionnaire](https://github.com/mattpocock/skills/tree/4588b32ecab9ecc9fc8cc6b6c5e7d675b6004b0d/skills/productivity/to-questionnaire). MIT License, copyright 2026 Matt Pocock. This text is rewritten for this collection.
