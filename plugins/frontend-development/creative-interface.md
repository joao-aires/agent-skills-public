# Creative interface work

Use this page when a product needs a distinctive visual direction or an expressive web experience, not only a competent implementation of an existing system. The `frontend-development` package includes interface-design, Impeccable and UI/UX Pro Max, so no separate upstream install is needed. Add technical expertise only for the project's actual stack.

Pro Max's local search needs Python 3. Browser drivers and application libraries are separate runtime capabilities. Impeccable's versioned launcher downloads its optional engine and documents a fallback when that is unavailable. The [bundled-methods reference](skills/interface-design/references/bundled-design-methods.md) records exact paths and limits.

## From a reference to an implementation

Example request: "Build an image-motion workspace with the craft and responsiveness of AlignCanvas. Use our React app and owned sample images; propose a direction, implement a ring preview with accessible controls, and verify desktop, mobile and reduced motion. No export in the first slice."

1. Inspect the actual reference and product constraints. Separate observation from inferred implementation. [AlignCanvas](https://aligncanvas.com/) publicly describes live WebGL scenes and WebCodecs export; its private framework and shaders are not established. Derive depth, continuity, hierarchy and feedback principles, and use original visuals and owned assets.
2. Let interface-design recommend contrasting directions on realistic content. The user chooses, modifies or delegates the choice. Record proposals, accepted preferences and constraints in the existing brief. Small changes inside an established product skip this round.
3. Use Pro Max searches only where candidate selection helps, and Impeccable for the relevant critique or refinement method. The activity owns feedback, scope and the shared record. This is conditional use of available skills and file tools, not an automatic dependency resolver.
4. Implement one complete slice. [Creative implementation](skills/interface-design/references/creative-implementation.md) covers React/Next.js boundaries, Motion versus GSAP, R3F/Three.js scenes, GLSL, deterministic loops and optional WebCodecs export. A plain HTML/CSS page does not need all of these.
5. Follow [rendered QA](skills/interface-design/references/rendered-qa.md): launch, capture, inspect, fix and recapture. Check keyboard, focus and failure recovery separately from screenshots. Invite feedback on the implemented result and update the brief rather than reopening every decision.

The [visual direction](skills/interface-design/references/visual-direction.md), hierarchy and measurement references keep their own concerns. The creative references cover missing transitions and mechanisms without copying upstream design databases or playbooks.

## Acceptance protocol

The runnable suite includes a design-proportionality case and a product-feedback planning case in [`evals/cases/`](https://github.com/joao-aires/agent-skills-public/blob/main/evals/cases/), mapped through [`flows.yaml`](https://github.com/joao-aires/agent-skills-public/blob/main/evals/flows.yaml). These are defined acceptance checks, not recorded proof of better agent performance. Use the [evaluation procedure](https://github.com/joao-aires/agent-skills-public/blob/main/evals/README.md) to keep actual execution evidence. Record the baseline/candidate comparison below as a separate study.

For a baseline/candidate comparison, build `frontend-development` at `main` before the change and at the candidate commit in separate disposable directories. Keep the same model and version, starting repository, prompt, supplied assets, tool permissions, time and token budget, browser and device profile, and user replies. Keep evaluator criteria out of the actor's context. Run each scenario at least three times per revision when resources allow, counterbalance order, and have reviewers assess anonymized outputs. Record deviations and incomplete runs. Compare quality and cost together; extra work is not automatic improvement.

For each run, keep: source, model and tool identities; prompt and replies; guidance actually read and routing; brief revisions; the generated diff; startup and check commands; screenshots and reviewer notes; keyboard and interaction checks; performance samples; failures and iteration counts. A baseline without the bundled skills is not expected to invoke them, so evaluate output and routing separately. No paid services or publication are needed. Browser, GPU, dependency and codec availability are capability gates, not reasons to fabricate passing checks.

| Dimension | Acceptance evidence |
| --- | --- |
| Product-specific craft | Composition, type and focal point fit the actual content; reviewers can explain why it is more than a recolored starter. |
| Usability | The primary task and a critical recovery path work; real content and long or narrow states stay readable. |
| Discovery and continuity | Consequential feedback shapes the brief and output; resumption reuses it; a small repair avoids a questionnaire. |
| Routing | The needed method is loaded and executed; routine work avoids gratuitous methods; direct invocation and unavailable-tool boundaries hold. |
| Motion | Purposeful, interruptible continuity; the reduced-motion or static path conveys the same content; no broken scroll or focus. |
| Accessibility | Keyboard, focus and relevant contrast or labels are measured; automated findings are triaged; untested assistive technology is disclosed. |
| Responsive and resilient behavior | Desktop and narrow captures are inspected; asset or scene failure and supported appearance modes are handled. |
| Performance | Agreed load, input, frame and memory budgets are checked on named hardware and browser; idle and background work is bounded. |
| Integrity | Complete built resources and licenses; accepted pins verify; no silent upgrades or source drift. |

Score craft, usability, motion, responsiveness, accessibility and performance from 0 to 4: 0 missing or broken, 1 major unresolved problems, 2 usable with material weaknesses, 3 meets the brief with evidence, 4 unusually strong with specific reviewer rationale. Use N/A with a reason for motion or export when the brief does not need it. A suggested adoption gate: every applicable dimension at least 3, no primary-task or accessibility blocker, no undisclosed evidence gap, and no regression against the baseline's existing behavior. Report raw scores and reviewer disagreements; a mean cannot hide a blocker. For an improvement claim, compare paired results and variance, include incomplete runs and show screenshots. No score guarantees AlignCanvas equivalence or taste.

## Maintenance and limits

[Source provenance](https://github.com/joao-aires/agent-skills-public/blob/main/docs/maintainers/sources.md#bundled-interface-methods) records fixed commits, licenses, resource mapping and runtime caveats. Update through Agent Depot plan, diff and update, keeping original bytes, then rebuild offline. Tests establish resource closure, labels, notices and executable local search. They do not prove installed-client routing, engine downloads, visual quality or WebCodecs compatibility; run those trials before making such claims. Linked inspiration is not redistributed application code or a license grant for its assets.
