# Breakdown: order the work and split it

This reference covers how to break work into increments that can be built and checked in order: inside one ticket, when `implement` or `fix` prepares a change, and across a milestone, when `plan` cuts tickets that several people or agents may build at the same time. Read it before ordering work by its dependencies or splitting it for parallel work.

## Prepare implementation

Use the accepted scope and existing breakdown. For a small change, identify the next action and its check. Expand the breakdown when dependencies, compatibility, recovery or verification need coordination. If the request stops at a breakdown, return that result within the authorized scope before changing application code.

### Establish the planning basis

- Agree on the outcome and completion evidence. Refine material gaps before assuming scope.
- Inspect affected architecture and contracts. Use [software-architecture](../../software-architecture/SKILL.md) after product refinement or when the feature changes consequential architecture, before dependent planning or implementation.
- Read [project conventions](../../project-conventions/SKILL.md) for existing constraints and [verification guidance](../../test/SKILL.md) for acceptance and evidence.
- Load optional stack/domain guidance selected through [composition](../../system/references/composition.md) only when relevant and available. Use service-contract design expertise for changed service behavior.

### Order the work by its dependencies

Start from a useful observable result and work backward to its prerequisites. A good increment joins enough of the application to prove something meaningful: a caller can exercise the operation, the necessary data changes occur, and a check can distinguish success from failure. Organizing the plan only by folders or technical layers can postpone discovery that those parts do not work together.

Put uncertain or constraining work early enough that it can change the remaining plan. For each increment, name the behavior it delivers, the important prerequisite and the evidence needed before moving on. Reuse the project's technical conventions to choose implementation detail. Include the consequences that apply:

| Affected concern | Include in the plan |
| --- | --- |
| UI or interaction behavior | UI/behavior design before dependent implementation |
| Persistence or consumers | Migration and compatibility work |
| Acceptance and regression risk | Focused tests and their evidence |
| Delivery and failure | Release and recovery consequences |

Make each step specific enough for another contributor to begin it:

- Identify the affected component or verified code location.
- Name the existing mechanism to reuse and the responsibility being added or changed.
- Identify the integration check that connects the increment to its consumer.

Label new components as proposals; do not invent existing files or function names. Leave ordinary local choices to implementation so the plan can accommodate new evidence without losing its intended outcome.

### Check the breakdown before dependent work

Before starting a dependent increment, apply [artifact assurance](../../artifacts/references/assurance.md): map material accepted requirements and failure/denial paths to concrete increments and observable verification, check design/sequence/plan contradictions, and mark consequential dependencies blocked until resolved. Record dependency-ordered increments, accepted design/target diagram references and verification/release implications in the ECR implementation strategy. Link the relevant design. When a slice needs pickup or coordination, follow the [issue contract](../../artifacts/references/types/issue.md). Return steps in the order they can actually be carried out. Make it clear which work is ready, which depends on a decision, and which can proceed independently. For changes to persisted data or deployed consumers, explain the order in which old and new versions can coexist and when cleanup becomes safe.

Keep the plan easy to revise when implementation produces new evidence. The reader should be able to start the next step and recognize when it is done without requiring a separate planning ceremony. A tracker, a document per slice and parallel agents are optional. Planning alone does not implement or deploy the work.

## Break a milestone into parallel tickets

Use this when `plan` breaks a milestone into tickets that several people or agents may build at the same time. It shapes the breakdown so that dispatch finds few overlaps. [`deliver`](../../deliver/SKILL.md) runs the tickets; [dispatch](../../system/references/dispatch.md#isolation-and-duplicate-work) and [running increments in parallel](#run-increments-in-parallel) own how parallel work then runs, merges and integrates.

### Set the objectives

A breakdown trades four costs against each other: elapsed time, tokens including rework, merge conflicts, and the coordination each ticket adds (its own briefing, context, check and merge). Parallel work buys time, not tokens. Say which costs matter most for this milestone and record the trade-off you chose in the parallel plan, such as "three lanes to finish this week, accepting one extra review round per lane".

### Predict what each ticket touches

For each ticket, list the paths it will probably write: modules, test folders, migrations, generated files and shared documents. Use the repository layout and the design description. Label paths that do not exist yet as proposed. The list is a starting write set, not a commitment. Implementation refines it, and the work order's `workspace.write_paths` starts from it.

Compare the lists before ordering the tickets. Two tickets that change the same shared state (a migration, contract, lockfile, generated file or standing document) are not independent. Resolve each such overlap in one of three ways:

- **Sequence them.** Run one after the other, and record the order as a dependency so a queue holds the second.
- **Move the overlap.** Put the shared change in an enabling ticket that both depend on.
- **Name an owner.** One ticket owns a hotspot for the period, and the others request their change through it.

An overlap in ordinary source files does not need any of these. The tickets can run in parallel; ownership guides where each change goes, and the ticket that merges second rebases and fixes the conflict.

Also record the interfaces each ticket consumes and produces: the APIs, schemas, events and types it uses and the ones it creates or changes. A ticket that consumes an interface another ticket produces depends on it, even when their paths do not overlap.
### Land shared contracts and evidence enablers first

When several slices depend on the same API, schema, event, interface or data model, make that contract its own enabling ticket and put it first. Its acceptance is the contract merged and checkable, such as the schema migrated, the interface compiled or the API specification validated, with stubs or fakes where consumers need them. The slices that consume it fan out once it merges. A contract each slice invents for itself becomes a merge conflict or an integration defect.

For a new product, the application skeleton is the first enabling ticket: the manifest, build, test and start commands on the stack the accepted design chose.

Write an enabling ticket only for contracts that are actually shared and settled enough to write down. An open design decision goes to `design`, not into an enabling ticket.

Put evidence enablers first as well: a starter fixture, an answer key for expected results, a smoke eval or test harness that later tickets use to show they work. Without them each ticket invents its own evidence, and the checks disagree.

### Give hotspots an owner

Some files change with nearly every feature. Name them in the plan and decide how each is handled:

| Hotspot | Usual handling |
| --- | --- |
| Routers, registries, dependency injection wiring, navigation, feature flags | One owning ticket per period; the others request entries, or each adds its own file where the project supports discovery |
| Migration numbering | Number migrations when they merge, or give one ticket the next number |
| Lockfiles and dependency manifests | Add dependencies in the enabling ticket, or regenerate the lockfile on the integration branch |
| CHANGELOG and release notes | Write entries per ticket in the project's fragment format, or collect them at integration |
| Generated files: clients, types, snapshots, catalogs | Regenerate on the integration branch after each merge instead of merging generated output by hand |
| Standing documents: SRS, design description, API specification | Change records hold the edits; fold them into the standing document one change at a time as each merges |

Record the owner and the handling in the project plan's dependencies section. [Run increments in parallel](#run-increments-in-parallel) owns the integration rules for generated files and standing documents. The [dispatch](../../system/references/dispatch.md#isolation-and-duplicate-work) rule for a named writer of shared files applies during execution.

### Write the parallel plan

End the breakdown with a short parallel plan in the project plan's work breakdown section:

- **Critical path:** the longest chain of dependent tickets. It sets the earliest finish however many workers there are.
- **First ready batch:** tickets with no unmerged prerequisite, starting with the enabling contract and evidence tickets.
- **Step by lane:** a table with one column per lane and one row per step, each ticket at the earliest step its dependencies allow, with its capability tier and check.
- **Frontier width:** how many tickets can run at once after the contracts land. More workers than that wait.
- **Hotspot owners:** each hotspot and its owner or handling.
- **Sequential note:** say when sequential work is cheaper.
- **Trade-off:** the objectives chosen above.

```markdown
| Step | Lane A | Lane B |
| --- | --- | --- |
| 1 | #39 schema and API contract (standard, ci) | #40 booking fixture and answer key (light, ci) |
| 2 | #41 reserve slot (deep, ci+grader; R3) | #42 confirmation screen (standard, ci) |
```

### Assign the tier and the check

Give each ticket a capability tier (`deep`, `standard` or `light`) and a check (`ci`, or `ci+grader` for R2 and R3 tickets and tickets that decide a gate). Choose the tier by what the work involves and the likely total cost to finish it, as [dispatch](../../system/references/dispatch.md#choose-the-capability-tier) defines. The work order carries both, and `deliver` calibrates them as tickets finish.

### Decide whether parallel work pays

Parallel work saves elapsed time only when the frontier is wider than one and the tickets are independent. Every parallel ticket also costs coordination: its own context and briefing, a review, a merge and an integration check. Prefer sequential work when:

- the critical path is most of the work, so the frontier stays narrow;
- most tickets change the same shared state or the same unsettled contract;
- the milestone is small enough that briefing and merging would take longer than building;
- the contract is still moving and every change would ripple through each parallel ticket.

Say which applies. The number of available workers is not a reason to split work that is not independent.

## Run increments in parallel

When the user explicitly authorizes parallel agents or branches, the same increments can proceed concurrently. This is a mode of implementation, not another activity or artifact: the accepted breakdown and notes already describe the slices, so no tracker or tickets are required. Keep the stopping point and review expectations the same. Without that authorization, work the increments sequentially, and prefer sequential work when coordination would cost more than it saves.

- **Model the slices as a dependency graph.** Start from the plan's dependencies, touched paths and hotspot owners when a [parallel breakdown](#break-a-milestone-into-parallel-tickets) exists. Give each slice its delivered behavior, real prerequisites and completion evidence. An edge is a prerequisite that must be resolved first, not a shared folder. Keep a ready frontier of slices whose prerequisites are merged.
- **Isolate and merge as dispatch says.** [Isolation and duplicate work](../../system/references/dispatch.md#isolation-and-duplicate-work) owns branches, worktrees, shared state and merge order. Use the integration branch, base and merge rule the user or project already defines, merge a slice only after its focused checks and review pass, and check the merged result on the integration branch.
- **Regenerate generated files on the integration branch.** Lockfiles, generated clients and types, snapshots and catalogs are outputs. After each merge, regenerate them from the merged sources and commit the result instead of merging two generated versions by hand.
- **Fold standing-document edits in one change at a time.** When parallel ECRs change the SRS, design description or API specification, the standing document is a hotspot. Apply each ECR's standing-document edits as that change merges, in merge order, on top of the previous one, rather than editing the standing document in every slice branch.
- **Recompute the frontier after each merge.** Start slices that just became ready, and give each worker its slice, context pointers and expected evidence instead of relaying the conversation.
- **Communicate with context pointers.** Point workers to the accepted requirements and design, the breakdown, relevant commits and saved notes. Keep shared exploration outside the repository when it is not durable project knowledge. Do not duplicate what a pointer already provides.
- **Close on the integrated result.** Run one review pass over the integrated diff, verify at the integration head, resolve or record material findings, and clean up the slice worktrees. Report merged, remaining and blocked slices with the evidence actually observed.
