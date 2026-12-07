# Add support for a tech stack

Use this guide to add language, framework or platform expertise without creating another development process. Start from a real project need and the [existing skill map](../sdlc-reference.md#skills-by-area). A new stack usually needs focused technical conventions; product decisions, system design, implementation and verification keep their existing owners.

The examples below use a hypothetical Elixir conventions skill. This collection does not package Elixir guidance; the example shows the shape of an extension, not an available capability.

## 1. Define the useful boundary

Describe the requests the addition should improve and the technologies that make its advice applicable. Check existing local and upstream guidance before adding another owner.

| Need | Change |
| --- | --- |
| A small variation within an existing stack | Add a conditional section or reference beside its owning skill |
| Coherent expertise useful across several activities | Add a supporting skill with a precise description and applicability |
| A separately useful installation choice | Add a plugin bundle containing the relevant skills and resources |
| A new user outcome with a different stopping point | Consider a task entry point; a new framework alone does not need one |

For example, Elixir service conventions could explain module and dependency management, request cancellation, database transactions, migrations, diagnostics and suitable verification tools. product-direction still selects useful scope; software-architecture and backend-design still establish boundaries and service contracts. The Elixir guidance would explain how the chosen stack realizes those decisions.

Keep accepted project choices. State defaults for compatible new projects and conditions for alternatives. Select guidance from actual installed capabilities; adding support must not cause unrelated Python applications to migrate or require every bundle to be installed.

## 2. Write the technical guidance

Place a skill at `plugins/<bundle>/skills/<name>/SKILL.md`. Use a clear discipline or technology name and keep the folder and frontmatter name identical. The [naming and invocation reference](../maintainer-reference.md#naming-and-invocation) explains the independent metadata dimensions.

An illustrative Elixir conventions skill could begin:

```yaml
---
name: elixir-conventions
description: Build, extend or review Elixir services; use for Elixir modules, request
  lifecycles, persistence, diagnostics and stack-specific verification.
metadata:
  scope: stack-specific
  stack: Elixir
  role: support
  invocation: both
user-invocable: false
---
```

Here, `invocation: both` describes usage, while `user-invocable: false` hides ordinary support from compatible clients' menus. It remains model-available. Use direct selection when the discipline itself has a useful requested outcome. Preserve native invocation controls when acquiring upstream skills; metadata does not implement routing or permissions.

Explain the technical decisions, applicability, failure boundaries and evidence needed to finish. Keep essential guidance in the skill and put substantial conditional detail in adjacent references, linked with a trigger. Consult current primary documentation when choosing APIs and defaults; record consequential compatibility or licensing limits. Avoid freezing an entire generated application into instructions.

Reuse generic methods through clear conditional pointers. Keep links within the independently installable bundle; another bundle's source path will not exist in a standalone installation. Describe optional expertise by capability for matching against the observed inventory; do not insert particular skill/plugin names into workflow routing. Retain essential behavior when specialist guidance is absent, using project evidence, general expertise and appropriate primary sources. For example, a service still needs transaction and recovery reasoning even without backend-design installed.

## 3. Package the capability

For an existing bundle, add the skill/resources and bump its `plugin.json` version. A new independently installable bundle needs `plugins/<bundle>/plugin.json`, using the [Python bundle manifest](../../plugins/backend-python-development/plugin.json) and [bundled schema](../../schemas/plugin.schema.json) as references. Give it its own name, description, version and applicable license metadata. Keep resources inside the package.

When acquiring upstream material, review its fit and redistribution terms, pin its accepted artifact commit in [agent-depot.json](../../agent-depot.json), and preserve licenses, dependency groups and invocation controls. Agent Depot maintains committed snapshots in their owning plugin folders; the builder applies declared adaptations and writes notices offline. Use the existing lock entries and [source-selection reference](sources.md) rather than copying an unreviewed installed skill. Put additional methods and project expectations in authored companion guidance; the [upstream maintenance policy](upstreams.md#the-records-and-their-owners) distinguishes that work from existing output adaptations and explicit packaging compatibility changes.

No global router registration is required. A precise skill description lets an agent match the actual capability and accepted stack. An ordinary new stack addition should not require edits to workflows. If an activity genuinely misses a class of decision, improve its capability-level reasoning rather than adding a route to the new skill name. See [architecture and selection](../architecture.md#select-and-compose-by-capability).

## 4. Update the reader-facing map

Keep each fact in its authoritative home:

| Changed capability | Update |
| --- | --- |
| New installation choice | README plugin table and installation selection examples where useful |
| New technical expertise | SDLC area catalogue; representative diagram examples only when they improve understanding |
| New source or adaptation | Lockfile and source-selection reference |
| Rename or replacement | Migration guide and every maintained reference |
| New bundle | CI coverage in `.github/workflows/validate.yml`; `--all` discovers manifests automatically |

The builder accepts explicit `--plugin` selections. The default is development alone; new technical bundles are not added implicitly. `--all` discovers all manifests for complete builds, and CI checks each package independently. Inspect callers and documented examples when deliberately changing selection policy.

Describe the supported scope and remaining platform limits. Adding a skill file, loading it successfully and observing correct agent behavior are separate milestones.

## 5. Verify the contribution

From a checkout with the [validation dependencies installed](../installation.md#build-the-bundles), run:

```bash
python scripts/validate_plugins.py
python scripts/check_collection.py
npm --prefix evals run lint
python -m unittest discover -s tests -v
```

Build into a fresh destination with explicit selections that include the addition. A new manifest participates in the all-plugin and independent CI builds automatically. Run `python scripts/check_collection.py --built <destination>` against a complete all-plugin build; that checker expects every package unless repeated `--plugin` arguments identify an intentionally selected build. Use both complete and independent builds for a packaging contribution. Check inventories, notices, resource parity and duplicate names before publishing. The [maintainer guide](../maintainer-reference.md#maintaining-the-collection) owns the general contribution checks.

Before claiming behavioral support, run appropriately scoped [evaluations](../../evals/README.md) and retain the evidence at the tested revision. Useful cases include a matching-stack implementation, an existing application whose different stack must remain intact, and a standalone installation missing optional methods. Verify relevant application behavior with the stack's real tools; package checks alone cannot establish it. Native, live-service and publication boundaries require their own capabilities and authorization.

For the illustrative Elixir extension, a representative path would be: design the service contract with generic methods, implement it using Elixir conventions, exercise meaningful service behavior with compatible tools, then verify the applicable build and delivery artifacts. Evaluate whether the agent applies that expertise within the requested activity and stops at the agreed outcome. A small bug fix should still remain a small bug fix.
