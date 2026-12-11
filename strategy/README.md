# Strategy plugin: business direction, evidence and commercial choices

The `strategy` plugin turns an ambiguous business or product idea into explicit, testable choices: who the customer is, where to play, how to win, how value is captured, why the advantage lasts and what would change the strategy.

It owns business strategy as a discipline. It does not own product requirements, product roadmaps, engineering change records, release plans or delivery. It follows the collection's kinds, metadata and connection rules, described on the [concepts page](https://github.com/joao-aires/agent-skills-public/blob/main/docs/concepts.md).

## Structure

The plugin has 12 skills: 11 activities and one shared reasoning model.

| Kind | Skills |
| --- | --- |
| Activities | `validate-idea`, `discover-customers`, `run-market-scan`, `define-positioning`, `design-business-model`, `plan-go-to-market`, `model-finances`, `raise-capital`, `set-strategy`, `review-strategy`, `build-strategic-roadmap` |
| Method | `business-strategy`: the shared reasoning model |

- **The activities carry the routing.** Each description says what the activity produces and the situations in which it applies. Each body owns the request, inputs, work, output, stopping point and handoff, and loads only the references the question needs.
- **`business-strategy` holds the logic**: the six strategy questions, modes, the option set, evidence discipline, and the references and templates. The agent does not select it on its own (`disable-model-invocation: true`). Activities read it, and a person can invoke it directly.
- **The activities form a cycle**: understand (`run-market-scan`, `discover-customers`, `validate-idea`), choose (`set-strategy`, `define-positioning`, `design-business-model`), commit (`build-strategic-roadmap`, `model-finances`, `plan-go-to-market`, `raise-capital`) and review (`review-strategy`). Each skill's `phase` metadata records its place. Review evidence reopens understand or choose, and the roadmap bets accepted in commit feed product definition at the start of the SDLC.
- **Each activity closes with a question.** It shows what it recorded and where, then asks whether to continue to the next activity, by name, or change the record. `business-strategy` holds the cycle and this rule.
- **Strategy is iterative.** The activities are ordered only where a real dependency exists. Evidence from any of them can reopen an earlier choice. `set-strategy` is the commit point: analysis becomes strategy only when it produces integrated choices, exclusions, falsifiers and an accepted or explicitly proposed brief.

## Entry points

Start from the question, not from the reference tree.

| Question | Activity | Typical output |
| --- | --- | --- |
| Is this idea coherent enough to pursue? | [validate-idea](skills/validate-idea/SKILL.md), triage mode | Premise, evidence, assumption ledger, go/investigate/stop |
| What evidence would change our mind? | [validate-idea](skills/validate-idea/SKILL.md), experiment mode | Test design, precommitted bars, evidence grade, decision |
| Who has the problem, and what do they do today? | [discover-customers](skills/discover-customers/SKILL.md) | ICP, status quo, jobs, evidence limits |
| What does the market or competition look like? | [run-market-scan](skills/run-market-scan/SKILL.md) | Market, segment, competitor profiles, opening |
| What is our position and value claim? | [define-positioning](skills/define-positioning/SKILL.md) | Category, alternatives, value, proof, switching anxiety |
| How do we capture value and make the economics work? | [design-business-model](skills/design-business-model/SKILL.md) | Model, pricing, packaging, unit economics, durability |
| How do we reach and launch to the buyer? | [plan-go-to-market](skills/plan-go-to-market/SKILL.md) | Motion, channels, launch sequence, funnel, first plan |
| What do the numbers say? | [model-finances](skills/model-finances/SKILL.md) | Driver model, scenarios, sensitivities, runway |
| Should we raise, and how much? | [raise-capital](skills/raise-capital/SKILL.md) | Readiness, round size, instrument, pipeline, runway |
| What should the strategy be? | [set-strategy](skills/set-strategy/SKILL.md) | Integrated choices, exclusions, falsifiers, brief |
| Does the strategy still hold? | [review-strategy](skills/review-strategy/SKILL.md) | Tripwires, challenge, continue/narrow/park/pivot/kill |
| What are the strategic initiatives and OKRs? | [build-strategic-roadmap](skills/build-strategic-roadmap/SKILL.md) | Outcomes, initiative portfolio, capacity, cadence |

## Records

These are local working records, not artifact types of the delivery lifecycle. Adapt them to the project's existing records and authority.

| Record | Template | Craft or owner | Home |
| --- | --- | --- | --- |
| Strategy brief | [strategy-brief.md](skills/business-strategy/assets/strategy-brief.md) | [Strategy brief guide](skills/business-strategy/references/strategy-brief-guide.md) | Project strategy records |
| Competitive analysis | [competitive-analysis.md](skills/business-strategy/assets/competitive-analysis.md) | [Competitive analysis guide](skills/run-market-scan/references/competitive-analysis-guide.md) | Alongside the market scan or strategy brief |
| Validation plan and bet record | [validation-plan.md](skills/business-strategy/assets/validation-plan.md), [bet-record.md](skills/business-strategy/assets/bet-record.md) | [validate-idea](skills/validate-idea/SKILL.md) | Strategy state or decision log |
| Interview guide | [interview-guide.md](skills/business-strategy/assets/interview-guide.md) | [discover-customers](skills/discover-customers/SKILL.md) | Discovery notes |
| GTM plan | [gtm-plan.md](skills/business-strategy/assets/gtm-plan.md) | [plan-go-to-market](skills/plan-go-to-market/SKILL.md) | Commercial planning record |
| Operating plan | [operating-plan.md](skills/business-strategy/assets/operating-plan.md) | [build-strategic-roadmap](skills/build-strategic-roadmap/SKILL.md) | Operating record for the period |
| Capital plan | [capital-plan.md](skills/business-strategy/assets/capital-plan.md) | [raise-capital](skills/raise-capital/SKILL.md) | Finance and fundraising records |
| Unit economics | [unit-economics-record.md](skills/business-strategy/assets/unit-economics-record.md) | [design-business-model](skills/design-business-model/SKILL.md) | Finance record by segment and period |
| Strategy state, review, decision log | [strategy-state-template.md](skills/business-strategy/assets/strategy-state-template.md), [strategy-review.md](skills/business-strategy/assets/strategy-review.md), [decision-log-template.md](skills/business-strategy/assets/decision-log-template.md) | [review-strategy](skills/review-strategy/SKILL.md) | Project strategy records |

## Reading paths

1. **Early idea**: [validate-idea](skills/validate-idea/SKILL.md) triage → [discover-customers](skills/discover-customers/SKILL.md) → validate-idea experiment → [set-strategy](skills/set-strategy/SKILL.md).
2. **Strategy decision**: [run-market-scan](skills/run-market-scan/SKILL.md) → [define-positioning](skills/define-positioning/SKILL.md) → [design-business-model](skills/design-business-model/SKILL.md) → [set-strategy](skills/set-strategy/SKILL.md) → [build-strategic-roadmap](skills/build-strategic-roadmap/SKILL.md).
3. **Launch**: [plan-go-to-market](skills/plan-go-to-market/SKILL.md) → [model-finances](skills/model-finances/SKILL.md) → validate-idea experiment.
4. **Ongoing strategy**: [review-strategy](skills/review-strategy/SKILL.md) → [set-strategy](skills/set-strategy/SKILL.md) when a choice changes.
5. **Fundraising**: [model-finances](skills/model-finances/SKILL.md) → [raise-capital](skills/raise-capital/SKILL.md).

## Connections

Skills link to each other inside the plugin at the point of use. Outside the plugin, a skill names the type of expertise it needs in a `## Composition` section and never names another plugin's skill:

- **Business and product**: product scope, priorities and evidence within an accepted strategy, such as the product direction work in `sdlc`.
- **Discipline**: user research for interviews, and research expertise with its report contract for durable market records.
- **Communication**: documentation and presentation expertise for briefs, pitch decks and data rooms.
- **Stack**: the affected technology when an experiment adds tracking or ships a pilot.

Without installed expertise, an activity uses project evidence and primary sources, and keeps its outcome, acceptance and stopping point.

## Boundaries

- **Delivery boundary.** Product direction, the PRD, the product roadmap, engineering change records and release plans are produced outside this plugin. They must stay consistent with an accepted strategy. Product evidence can reopen a strategy question but does not choose the business direction.
- **No artifact contracts.** The records in `assets/` are starting shapes. This plugin adds no artifact types, homes or evidence contracts.
- **No fabricated evidence.** Customer quotes, market sizes, purchase intent, competitor capability and unit economics must be observed, cited or labelled as assumptions. A framework structures reasoning; it does not prove a market fact.
- **No permission implied.** A recommendation is not an accepted commitment. Only the decision owner's acceptance makes a strategy or a price change authoritative.

## Authority and optional tools

The plugin declares no MCP servers and no external data sources. Reading a repository, contacting customers, running a pilot, changing prices, contacting investors or publishing a strategy needs action scope from the request and the relevant account or system access. Legal, tax and securities advice, valuation opinions and formal compliance determinations are outside its authority.

## Maintenance

Owning sources are `plugins/strategy/skills/*/SKILL.md`, the references under each skill's `references/` and the templates under `business-strategy/assets/`. Update this README when the activity set, the shared model or the connections change. Validate with `scripts/validate_plugins.py`, `scripts/check_collection.py` and the repository tests, and record source decisions in [references/sources.md](references/sources.md).
