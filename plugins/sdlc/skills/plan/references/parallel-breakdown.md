# Parallel breakdown

Use this reference when `plan` breaks a milestone into tickets that several people or agents may build at the same time. It shapes the breakdown so that dispatch finds few overlaps. [Dispatch](../../system/references/dispatch.md#isolation-and-duplicate-work) and [parallel increments](../../system/references/implementation-preparation.md#parallel-increments-optional) own how parallel work then runs, merges and integrates.

## Predict what each ticket touches

For each ticket, list the paths it will probably write: modules, test folders, migrations, generated files and shared documents. Use the repository layout and the design description. Label paths that do not exist yet as proposed. The list is a starting write set, not a commitment. Implementation refines it, and the work order's `workspace.write_paths` starts from it.

Compare the lists before ordering the tickets. Two tickets whose write sets overlap are not independent. Resolve each overlap in one of three ways:

- **Sequence them.** Run one after the other, and record the order as a dependency so a queue holds the second.
- **Move the overlap.** Put the shared change in an enabling ticket that both depend on.
- **Name an owner.** One ticket owns a hotspot for the period, and the others request their change through it.

## Land shared contracts first

When several slices depend on the same API, schema, event, interface or data model, make that contract its own enabling ticket and put it first. Its acceptance is the contract merged and checkable, such as the schema migrated, the interface compiled or the API specification validated, with stubs or fakes where consumers need them. The slices that consume it fan out once it merges. A contract each slice invents for itself becomes a merge conflict or an integration defect.

Do this only for contracts that are actually shared and settled enough to write down. An open design decision goes to `design`, not into an enabling ticket.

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
- **First ready batch:** tickets with no unmerged prerequisite, starting with the enabling contract tickets.
- **Frontier width:** how many tickets can run at once after the contracts land. More workers than that wait.
- **Hotspot owners:** each hotspot and its owner or handling.
- **Sequential note:** say when sequential work is cheaper.

## Decide whether parallel work pays

Parallel work saves elapsed time only when the frontier is wider than one and the tickets are independent. Every parallel ticket also costs coordination: its own context and briefing, a review, a merge and an integration check. Prefer sequential work when:

- the critical path is most of the work, so the frontier stays narrow;
- most tickets touch the same files or the same unsettled contract;
- the milestone is small enough that briefing and merging would take longer than building;
- the contract is still moving and every change would ripple through each parallel ticket.

Say which applies. The number of available workers is not a reason to split work that is not independent.
