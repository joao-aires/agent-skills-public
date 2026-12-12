# Strategy plugin: business direction, evidence and commercial choices

The `strategy` plugin turns an ambiguous business or product idea into explicit, testable choices: who the customer is, where to play, how to win, how value is captured, why the advantage lasts and what would change the strategy. It does not own product requirements, product roadmaps, engineering change records, release plans or delivery.

## Skills

Eleven activities each own a request, output, stopping point and handoff. [business-strategy](skills/business-strategy/SKILL.md) is the shared method: strategy questions, modes, evidence discipline and templates. Activities read it; only a person invokes it directly.

| Phase | Activities |
| --- | --- |
| Understand | [run-market-scan](skills/run-market-scan/SKILL.md), [discover-customers](skills/discover-customers/SKILL.md), [validate-idea](skills/validate-idea/SKILL.md) |
| Choose | [set-strategy](skills/set-strategy/SKILL.md), [define-positioning](skills/define-positioning/SKILL.md), [design-business-model](skills/design-business-model/SKILL.md) |
| Commit | [build-strategic-roadmap](skills/build-strategic-roadmap/SKILL.md), [model-finances](skills/model-finances/SKILL.md), [plan-go-to-market](skills/plan-go-to-market/SKILL.md), [raise-capital](skills/raise-capital/SKILL.md) |
| Review | [review-strategy](skills/review-strategy/SKILL.md) |

The phases name outcomes, not a compulsory order. Evidence from any activity can reopen an earlier choice. `set-strategy` is the commit point: analysis becomes strategy only with integrated choices, exclusions, falsifiers and an accepted or proposed brief. Accepted roadmap bets enter delivery as epics.

Records are local working shapes, not delivery artifact types. Templates live in `skills/business-strategy/assets/`, from the [strategy brief](skills/business-strategy/assets/strategy-brief.md) to the [strategy state](skills/business-strategy/assets/strategy-state-template.md); adapt them to the project's existing records.

## Optional expertise and fallback

A skill names the expertise it needs in its `## Composition` section by capability: product scope within an accepted strategy, user research, durable research records, documentation and presentation, and the affected technology stack. Without installed expertise, an activity uses project evidence and primary sources and keeps its outcome, acceptance and stopping point.

## Boundaries

- Customer quotes, market sizes, purchase intent, competitor capability and unit economics must be observed, cited or labelled as assumptions.
- A recommendation is not a commitment. Only the decision owner's acceptance makes a strategy or price change authoritative.
- Product evidence can reopen a strategy question but does not choose the business direction.

## Authority and optional tools

The plugin declares no MCP servers or external data sources. Contacting customers or investors, running a pilot, changing prices or publishing a strategy needs scope from the request and account access. Legal, tax, securities and valuation advice are outside its authority.

## Maintenance

Bump the version in `plugin.json` when packaged content changes. Edit `skills/*/SKILL.md`, their references and the templates in `business-strategy/assets/`. Record source decisions in [references/sources.md](references/sources.md).
