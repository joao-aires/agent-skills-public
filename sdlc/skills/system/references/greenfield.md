# Greenfield foundation path: from an idea to the first milestone

Use this path when a new product starts from an idea, with no code and few documents. It names which activity writes which standing document and when. It is a path through the ordinary activities, not an activity of its own: each step stops at its activity's stopping point, and the person or host decides what follows. For an existing product, resume at the affected decisions and update only the standing documents the change touches.

## Principles

- **Standing documents start proposed.** Each is created `proposed` when its first content is known and becomes `accepted` when its owner accepts it. The [catalog](../../artifacts/references/catalog.md#the-standing-set) lists the set and each [type reference](../../artifacts/references/types/README.md) holds its readiness checks.
- **Just in time, per milestone.** Write the sections the next milestone depends on, not the whole set up front. A section no milestone needs yet stays a heading with "not yet needed" and the milestone that will need it.
- **ECRs start with the first buildable slice.** Before that, decisions live in the standing documents and ADRs. Each change after that has an ECR that points at SRS IDs and design sections and updates the standing documents it affects.
- **No topic documents.** A topic that comes up, such as a permission model, an ontology or an integration, goes into the standard document the [routing table](../../artifacts/references/catalog.md#topic-to-document-routing) names.
- **Scale the depth.** A personal tool needs a short purpose and constraints note, not a business plan. Use [project fit](project-fit.md).

## The path

| Step | Activity | Writes or updates | Useful result before moving on |
| --- | --- | --- | --- |
| 1. Purpose and direction | `define`, with `product-direction` and business strategy expertise when commercial direction is open | [PRD](../../artifacts/references/types/prd.md), proposed | Intended user, problem, current workaround, outcome, scope and non-goals, success signal, first slice and milestone order. Evidence is separated from demand or revenue hypotheses. |
| 2. Requirements | `analyze`, with `requirements-engineering` | [SRS](../../artifacts/references/types/srs.md), proposed: the requirements the first milestone needs, with stable IDs and quality targets | Testable requirements and acceptance for the first useful experience; open decisions with owners. |
| 3. Design | `design`, with `software-architecture`, `software-security` and interface expertise | [SDD](../../artifacts/references/types/sdd.md) (context, constraints, building blocks, the sections the software types require), [ADRs](../../artifacts/references/types/adr.md), [UX/UI design spec](../../artifacts/references/types/design-spec.md) for the first screens, [API specification](../../artifacts/references/types/api-spec.md) for the first interfaces, [security and privacy design](../../artifacts/references/types/security-and-privacy.md) when the product holds personal or sensitive data | Options compared, consequential claims (licensing, pricing, platform, protocol) verified, decisions recorded as ADRs and accepted or blocked. |
| 4. Plan the milestones | `plan` | [Project plan](../../artifacts/references/types/project-plan.md): rough milestones from the PRD, then the first milestone with entry and exit criteria, its slices and tickets once its design is accepted; later milestones stay outlines | Each ticket points at SRS IDs, SDD sections and screens. |
| 5. Test approach | `test` | [Test plan](../../artifacts/references/types/test-plan.md): levels, CI gates and the first milestone's exit gates; evaluation sets for AI components | The milestone's exit criteria can be checked. |
| 6. Foundations | `setup` | [README and CONTRIBUTING](../../artifacts/references/types/repository-readme.md), proposed, with planned commands marked; the artifact home map; project instructions and an engagement state pointer | A contributor knows where each document lives and how the repository will be built. |
| 7. Readiness for the first milestone | `plan` | Readiness answer in the project plan | Ready, ready with limits or not ready, with what is missing, the loose ends and a recommendation. |
| 8. First buildable slice | `implement`, then `test` | The first [ECR](../../artifacts/references/types/ecr.md), work products, verification evidence; accepted documents updated with what was built | A verified slice. Implemented-state SDD views are reconciled with what was actually built. |

Steps 1 to 6 often overlap. Requirements and design can run as parallel threads; keep them straight with [engagement state](engagement-state.md). The order shows dependencies, not required meetings, invocations or files. A file named after a phase does not prove the phase happened.

## Ready for the first milestone

The milestone's entry criteria come from the project plan. For a greenfield product they usually are:

- the PRD and the SRS sections the milestone needs are accepted;
- the SDD sections the milestone's slices touch are accepted, and the decisions behind them are accepted ADRs, not proposed ones;
- the API specification covers each interface the milestone exposes, with semantics, errors and auth, not only a list of endpoints;
- the test plan names the milestone's exit gates;
- accounts, access and environments the slices need are ready.

Everything else can stay proposed. Report what is missing rather than writing documents no milestone needs yet.

## Carry consequential decisions across phases

Use the [consequential finding policy](authority.md#consequential-findings) whenever an issue changes the product or operating constraints. Specialists investigate facts and options; the policy decides whether a user decision is needed. Keep proposed and accepted choices distinct, and carry answers into the dependent requirements, design, tests and plan.

If the user rejects a critical dependency's terms or capabilities, keep the product requirement and reopen the affected design. Compare replacements against the required behavior, portability, accessibility and maintenance needs. Do not silently change the product or treat a prototype as production-ready. A bounded technical spike is evaluation evidence, labelled as disposable, not an accepted production commitment.
