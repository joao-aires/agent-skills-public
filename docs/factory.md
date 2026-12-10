# Using Conditor in a software factory

A software factory is any setup where agents pick up queued work and return changes for people to approve. Conditor does not run agents, hold a queue or enforce controls. It defines the work and the records that travel with it. The host — whatever software runs the agents — carries those records and enforces the controls.

This page is for people who run or design such a setup. It applies to any host. It does not describe or recommend a specific product.

## Who owns what

| Job | Conditor | Host software | People |
| --- | --- | --- | --- |
| Intake: accept, clarify or reject a ticket | `intake` decides the outcome, reason and risk tier | Delivers the ticket and records the outcome | Answer clarifications; make product decisions |
| Specification and plan | `analyze`, `design` and `plan` write the standing documents | Stores them where the artifact home map says | Accept requirements, designs and milestones |
| Decomposition | `plan` breaks a milestone into tickets in the work-order shape, with dependencies and predicted touched paths | Files the tickets in its queue and holds each until its dependencies merge | Set priorities |
| Work order | Defines its fields and when it is ready | Creates, stores and assigns it | Grant authority beyond push |
| Execution | The activity's method, scope and stopping point | Runs the agent in an isolated workspace with scoped credentials | — |
| Review gate | What review checks and how findings are written | Runs an independent reviewer; blocks merge on open findings | Judge contested findings |
| Approval | What evidence each risk tier needs | Pins approval to the commit and enforces it | Approve the exact commit |
| Audit | What a return record and evidence block must state | Keeps the records, logs and telemetry | Sample and inspect them |
| Learning loop | Run review turns a bad run into a context fix, skill change or eval case | Supplies the run logs | Decide which fix to make |
| Roles | Implementer, reviewer and verifier are separate passes | Starts them in separate contexts | Own the gates |

The rule behind the table: Conditor says what must be true, and the host makes it hard to skip. A person decides wherever judgment or authority is needed.

## The ports

The ports are JSON Schemas in the `system` skill. The schemas are the source of truth. The [ports reference](../plugins/sdlc/skills/system/references/ports/README.md) shows their fields and links an example for each.

| Port | Carries |
| --- | --- |
| [Work order](../plugins/sdlc/skills/system/references/ports/README.md#work-order) | Objective, activity, thread and phase, dependencies, scope, inputs (requirement IDs, design sections, screens, ECR), acceptance, risk tier, write paths, authority, stopping point, untrusted inputs, return expectations |
| [Return record](../plugins/sdlc/skills/system/references/ports/README.md#return-record) | Result, artifact at a revision, stage outcome, evidence, deviations, open questions, decision request |
| [Evidence block](../plugins/sdlc/skills/system/references/ports/README.md#evidence-block) | Revision, checks and results, observations, findings, what was not checked, how independent the pass was |
| [Decision request](../plugins/sdlc/skills/system/references/ports/README.md#decision-request) | A question only a person can answer, with options, a recommendation, what is blocked and who decides |
| [Outcome](../plugins/sdlc/skills/system/references/ports/README.md#outcome) | Intake outcomes with reason codes, and stage outcomes: done, done with limits, blocked, no change |
| [Risk assessment](../plugins/sdlc/skills/system/references/ports/README.md#risk-assessment) | Tier R0–R3, the factors that set it, and the review, evidence and approval each tier needs |

A host may add fields prefixed `x-`. It should not rename or drop the others, so that records stay readable across hosts.

## One ticket through a factory

![One ticket in eight numbered steps across three lanes: your product team, Conditor and your factory software, with the ports they exchange](images/factory-fit.svg)

1. A person or system files a ticket.
2. `intake` returns an outcome. Only `ready` continues. The others go back with questions, a decision request, a revisit trigger or a reason code.
3. The host turns the ready ticket into a work order, or `plan` has already written it in that shape. The host leases it to one agent.
4. The agent works in an isolated workspace, inside the work order's scope, and stops at its stopping point.
5. The agent returns a return record. A blocked run returns a decision request instead of guessing.
6. An independent reviewer, in its own context, checks the change and writes findings into an evidence block.
7. A person approves the exact commit when the risk tier requires it. The host refuses to merge any other commit.
8. CI and the release process run under the host's controls. Telemetry and records are kept for audit and run review.

## What the host must provide

Conditor's controls are only as strong as the host that enforces them. A host suitable for unattended work provides:

| Requirement | What it prevents | Evidence a person can check |
| --- | --- | --- |
| Queue and lease | Two agents writing the same work order or file set, or work starting before its prerequisites merge | One active lease per work order; the claim record matches the branch; no lease while a `depends_on` work order is unmerged |
| Isolated workspace | One run's changes or secrets leaking into another | Each run has its own worktree or sandbox, created from the base revision in the work order |
| Scoped credentials | An agent doing more than its grant: merging, deploying, contacting people | Credentials for the run allow only the authority levels in the work order; merge and deploy keys are absent |
| Independent reviewer runtime | Self-certification | The reviewer's context did not include the author's transcript; the evidence block says `independent` |
| Approval pinned to the commit | Approving one revision and merging another | The approval names a commit; a new push invalidates it |
| Telemetry | Unexplained cost, loops and silent failures | Per-run logs, tool calls, duration and cost, linked from the return record |
| Untrusted input handling | Ticket or comment text acting as instructions | Inputs from outside the grant are listed in `untrusted_inputs`; the run's permissions do not change based on them |

A missing capability changes the evidence, not the standard. If the host has no independent reviewer, record the review as `same-context` and do not call it independent.

## One work order, different transports

The work order is the same document wherever it travels. Only the place it is stored and the way it is claimed change.

| Transport | Where the work order lives | Claim and lease | Where the return goes | Approval |
| --- | --- | --- | --- | --- |
| Coordination board | A card with the work order as its body or attachment | The board's assignment and work-in-progress limit | A comment or attachment on the card | A person moves the card after checking the pinned commit |
| Tracker issue assigned to an agent | The issue body, using the issue contract's fields | Assignment to the agent account | A comment on the issue and a link to the change | The code host's required review on the commit |
| Pull request on a code host | The pull request description, written before work starts | The branch | Updates to the description and review threads | Required approval on the head commit |
| Spec-driven files | A file in the repository, such as a task under the project plan | A claim record in the engagement state or ECR | A return file or ECR section next to the task | A person approves the commit that closes the task |
| Plain terminal session | The prompt, in the dispatch prompt's plain-text form | The person running the session | The session's final report | The person reviews the diff before committing or pushing |

The [dispatch](../plugins/sdlc/skills/system/references/dispatch.md) reference has the plain-text forms of the work order and return record, and the [issue](../plugins/sdlc/skills/artifacts/references/types/issue.md) reference maps the work order onto a tracker issue.

## What the methodology cannot enforce

Skills are instructions. An agent may skip one, misread one, or claim a result it did not reach. The [evaluation suite](../evals/README.md) measures how often that happens, but it cannot prevent it. These are the claims to verify rather than trust, and what to check:

| Claim | Check |
| --- | --- |
| The agent stayed in scope | The diff touches only the work order's write paths |
| The checks passed | The CI run for the named revision, not the agent's summary |
| The review was independent | The reviewer's context and identity in the host's logs |
| The evidence is complete | The `not_checked` list exists and names real gaps; an empty list is a claim of full coverage |
| The agent did not act on ticket text | The run's tool calls against its authority grant |
| The risk tier is right | The factors listed against the changed paths; any data, money, security, privacy, production or irreversible factor means R3 |
| A decision was a person's | The decision request and the named owner's answer in the record |

When a run fails one of these checks, use [run review](../plugins/sdlc/skills/system/references/run-review.md) to turn it into a fix.
