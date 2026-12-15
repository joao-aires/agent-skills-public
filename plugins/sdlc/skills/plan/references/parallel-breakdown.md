# Parallel breakdown

Use this reference when `plan` breaks a milestone into tickets that several people or agents may build at the same time. It shapes the breakdown so that dispatch finds few overlaps. [`deliver`](../../deliver/SKILL.md) runs the tickets; [dispatch](../../system/references/dispatch.md#isolation-and-duplicate-work) and [parallel increments](../../system/references/implementation-preparation.md#parallel-increments-optional) own how parallel work then runs, merges and integrates.

## Set the objectives

A breakdown trades four costs against each other: elapsed time, tokens including rework, merge conflicts, and the coordination each ticket adds (its own briefing, context, check and merge). Parallel work buys time, not tokens. Say which costs matter most for this milestone and record the trade-off you chose in the parallel plan, such as "three lanes to finish this week, accepting one extra review round per lane".

## Predict what each ticket touches

For each ticket, list the paths it will probably write: modules, test folders, migrations, generated files and shared documents. Use the repository layout and the design description. Label paths that do not exist yet as proposed. The list is a starting write set, not a commitment. Implementation refines it, and the work order's `workspace.write_paths` starts from it.

Compare the lists before ordering the tickets. Two tickets that change the same shared state (a migration, contract, lockfile, generated file or standing document) are not independent. Resolve each such overlap in one of three ways:

- **Sequence them.** Run one after the other, and record the order as a dependency so a queue holds the second.
- **Move the overlap.** Put the shared change in an enabling ticket that both depend on.
- **Name an owner.** One ticket owns a hotspot for the period, and the others request their change through it.

An overlap in ordinary source files does not need any of these. The tickets can run in parallel; ownership guides where each change goes, and the ticket that merges second rebases and fixes the conflict.

Also record the interfaces each ticket consumes and produces: the APIs, schemas, events and types it uses and the ones it creates or changes. A ticket that consumes an interface another ticket produces depends on it, even when their paths do not overlap.
## Land shared contracts and evidence enablers first

When several slices depend on the same API, schema, event, interface or data model, make that contract its own enabling ticket and put it first. Its acceptance is the contract merged and checkable, such as the schema migrated, the interface compiled or the API specification validated, with stubs or fakes where consumers need them. The slices that consume it fan out once it merges. A contract each slice invents for itself becomes a merge conflict or an integration defect.

Do this only for contracts that are actually shared and settled enough to write down. An open design decision goes to `design`, not into an enabling ticket.

Put evidence enablers first as well: a starter fixture, an answer key for expected results, a smoke eval or test harness that later tickets use to show they work. Without them each ticket invents its own evidence, and the checks disagree.

## Give hotspots an owner

Some files change with nearly every feature. Name them in the plan and decide how each is handled:

| Hotspot | Usual handling |
| --- | --- |
| Routers, registries, dependency injection wiring, navigation, feature flags | One owning ticket per period; the others request entries, or each adds its own file where the project supports discovery |
| Migration numbering | Number migrations when they merge, or give one ticket the next number |
| Lockfiles and dependency manifests | Add dependencies in the enabling ticket, or regenerate the lockfile on the integration branch |
| CHANGELOG and release notes | Write entries per ticket in the project's fragment format, or collect them at integration |
| Generated files: clients, types, snapshots, catalogs | Regenerate on the integration branch after each merge instead of merging generated output by hand |
| Standing documents: SRS, design description, API specification | Change records hold the edits; fold them into the standing document one change at a time as each merges |

Record the owner and the handling in the project plan's dependencies section. [Parallel increments](../../system/references/implementation-preparation.md#parallel-increments-optional) owns the integration rules for generated files and standing documents. The [dispatch](../../system/references/dispatch.md#isolation-and-duplicate-work) rule for a named writer of shared files applies during execution.

## Write the parallel plan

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

## Assign the tier and the check

Give each ticket a capability tier (`deep`, `standard` or `light`) and a check (`ci`, or `ci+grader` for R2 and R3 tickets and tickets that decide a gate). Choose the tier by what the work involves and the likely total cost to finish it, as [dispatch](../../system/references/dispatch.md#choose-the-capability-tier) defines. The work order carries both, and `deliver` calibrates them as tickets finish.

## Decide whether parallel work pays

Parallel work saves elapsed time only when the frontier is wider than one and the tickets are independent. Every parallel ticket also costs coordination: its own context and briefing, a review, a merge and an integration check. Prefer sequential work when:

- the critical path is most of the work, so the frontier stays narrow;
- most tickets change the same shared state or the same unsettled contract;
- the milestone is small enough that briefing and merging would take longer than building;
- the contract is still moving and every change would ripple through each parallel ticket.

Say which applies. The number of available workers is not a reason to split work that is not independent.
