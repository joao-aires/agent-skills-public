# Exploratory diagrams

These diagrams are **alternatives under exploration** for the documentation in [decision 0001](../../decisions/0001-conditor-restructure.md). They show the model described in [concepts](../../concepts.md), using the current skill names. The diagrams in `docs/images/` stay canonical, and only the decision record links here. Any diagram adopted later will be regenerated from metadata where possible.

Each file is a self-contained SVG that follows the reader's light or dark theme. They share one visual language:
- One colour per skill kind: system slate, activity blue, method green, workflow amber, upstream violet.
- A dashed outline marks things outside Conditor: host software and fallbacks.
- Red marks feedback and reopened decisions.

| Diagram | Question it answers |
| --- | --- |
| ![Conditor overview](conditor-overview.svg) | What is Conditor? Its two lines, its plugins and the activity → artifact → evidence spine |
| ![Skill anatomy](skill-anatomy.svg) | What is a skill, and what does it cost in context? Kinds, metadata and the three loading layers |
| ![How capabilities connect](capabilities-connect.svg) | How do skills use each other without naming each other? Route, compose, hand off and the six connection types |
| ![Repository map](repo-map.svg) | Where do I edit, and what is generated? Sources, the builder, bundles and checks |
| ![Lifecycle with the intake gate](lifecycle-intake.svg) | How does work move from strategy to operations, and where is the gate? |
| ![The cycle](lifecycle-cycle.svg) | The seven phases as a loop, with the activities, feedback and reopens |
| ![Parallel threads](lifecycle-threads.svg) | How do requirements, design, implementation, testing and operations run at once, with one focus? |
| ![Starting situations](starting-situations.svg) | Which activities does each common starting point go through, and where does it stop? |
| ![Artifacts by plane](artifacts-planes.svg) | Which records exist, which activity produces them, and why the ECR is the working record |
| ![Roles across the lifecycle](roles-lifecycle.svg) | Which company role leads or contributes in each phase? |
| ![One ticket through a software factory](factory-fit.svg) | How does Conditor work inside a software factory? One ticket in eight steps across three lanes |
| ![Who owns what in a factory](factory-ownership.svg) | Which jobs Conditor, your product team and your factory software own |

## Known limits

- The roles diagram adds founder/strategist and security engineer, which the [roles table](../../sdlc.md#roles-across-the-phases) does not list. It marks them with an asterisk.
- Some placements are interpretations, not documented facts:
  - `review` sits under testing.
  - Which activity typically produces each artifact.
  - The ownership marks in the factory diagrams.
- Text renders at about 11px at GitHub's content width.
- The generator that produced these files is not part of the repository, so a rename needs a manual edit. Labels were last checked against the skill and artifact names at the restructure; the artifacts diagram now names the software design description.
- Diagrams generated from metadata are not built yet.
