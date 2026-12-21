# Probes: test one rule or one layout, then delete

Read when the question is narrow and the answer will be thrown away: does a rule hold up, or which of a few layouts works for one page. For a prototype of the whole product, read [specified prototype](specified-prototype.md).

Write one paragraph at the top of every probe: the decision it informs, the claim being checked, and what result would change the design. Someone returning later uses it to check that the right thing was built.

## Logic probe: does the rule hold up?

Use it when a rule, state model or data shape looks right on paper but nobody has pushed real cases through it. For example: when two facts about the same thing disagree, does the conflict rule fire only when it should? What happens to a commitment when the work item it follows is reopened? Do stacked discounts ever produce a negative total?

- Put the rule in one pure module, with no page code inside it: a reducer, an explicit state machine or a few functions over plain data. If the probe confirms the rule, this module is the part that can move into the real code.
- Wrap it in one self-contained HTML file that opens by double-click. Show the full current state after every action, in the domain's words.
- Offer free play (one button per action, in any order) and a few guided scenarios that reset to a known start: the normal path, a boundary or partial success, a duplicate or retry, an action that should be refused, and a reversal.
- Hand it to the person who owns the question. The useful findings are surprises ("that shouldn't be possible"); record each with the steps that produced it.

## Layout probe: which structure works for this page?

Use it when a running application already has the page and the question is its structure: tabs or one long page, a table or cards, where the primary action sits.

- Build two to five variants that differ in structure (layout, hierarchy, reading order, primary action), not in colour, copy or spacing. Give every variant the same purpose, content and data.
- Host them in the existing page, with its real header, navigation and data, and switch between them with a URL parameter such as `?variant=`. An empty new route hides the problems a real page shows. Keep the switcher visibly separate from the design, and make sure it cannot ship.
- Record which variant won and why, or which combination, or what all of them ruled out. Then rewrite the winner properly and delete the variants and the switcher.

## Rules for both

- No persistence, tests, migrations or polish beyond what makes the probe run. Persistence is the thing being checked, not a dependency.
- Record the question, the observation, the verdict, its confidence and what would reverse it in the design record or the change's validation section.
- Delete the probe, or park it on a throwaway branch and link it. Never promote its code, and never extend it to a second question.
