# Coordination storage: the engineering workspace

The engineering workspace is the **authoritative home for change-oriented engineering knowledge and standalone engineering research**, parallel to the application's source repository. It does not prescribe an issue tracker, wiki, folder tree, API schema, or synchronized duplicate store. Use [`artifacts`](../../SKILL.md) to choose the record and its content; this reference handles discovery, identity, persistence, revision and cross-system references only. The requested activity controls when and whether writes are authorized.

## Resolve the workspace before editing

1. Inspect project/user instructions for an existing workspace, ECR/document links, app repository mapping and authorized actions. Inspect the work item's supplied references and existing records before creating one.
2. If configured, use its designated authoritative home. A workspace may be **filesystem files** outside the application repo, a separate Git repo, or supported document/issue services such as Linear or Plane. An integration must actually be connected/available; plugin installation or a product mention does not establish access.
3. **The ECR defaults to `docs/changes/` in the application repository** and needs no storage question. **Whenever an engineering activity needs to persist another change-oriented record, a research report or a product feedback analysis and no authoritative home or explicit storage preference exists**, an **interactive agent must ask the user which storage they want before choosing one**. This applies to `analyze`, `design`, implementation preparation, `implement` and other phase entry points—not only `setup`. Ask one concise choice: an authorized filesystem folder (possibly a sibling Git repo), an **existing connected** document/tracker service, or **no persistence / inline only**. Offer a sensible filesystem path as a proposal, not an action. If the selected location/path still needs authorization, clarify that boundary before writing. Do **not** choose filesystem or a connected service merely because it exists.
4. **Respect the answer across later phases.** Once the user chooses a usable home, verify access and record a portable discovery pointer in the repository's docs home map; never re-ask while that authority remains valid. If the user chooses inline only, return clearly unpersisted results and do not re-ask unless the preference changes. A task explicitly restricted to read-only/inline output already answers the storage question.
5. **Without interactive feedback** (unattended/event task) or when the user has not yet answered, continue independent authorized analysis, return the structured outcome **unpersisted**, and surface the precise storage-choice blocker; do not claim durable completion or write to a guessed root. If a configured authority is temporarily unavailable, preserve that authority and ask about restoring access rather than silently migrating providers.
6. Distinguish authority (where the primary record is edited) from visibility (links/previews in tickets, PRs or docs). Never silently switch authorities on provider failure, or create divergent authoritative copies.

Read [filesystem workspace](#filesystem-workspace) for its layout and updates; read [provider-neutral integrations](providers.md) when using external documents, trackers or mixed backends. After a first-time choice in **setup or any SDLC phase**, establish a **portable discovery pointer** in the repository's docs home map (not in an agent instruction file) when authorized: chosen backend, how to resolve/access the root from a fresh checkout, record discovery convention and history/permissions. Prefer relative-to-shared-root references or stable remote URLs over personal machine paths. The pointer only describes an existing authorized authority; it is not a request to create or synchronize a second authority.

## Filesystem workspace

Choose this when the project has an authorized directory separate from the application's source tree: a sibling folder, a subfolder of a wider parent work area outside the app repository, or a standalone Git repository (preferred for collaboration). A sibling under a known authorized parent can be suggested; never create it, write outside allowed roots or infer an arbitrary path before authorization.

- **Start small.** Establish only the smallest discoverable parent or index needed, and create a real record only for performed work. No empty stubs or placeholder diagrams.
- **Follow the project's layout.** Use its folder conventions, naming, Markdown linking and index. The project's own [ECR layout](../homes.md#repository-artifact-home-map) decides whether a change is one file or a folder. If an ECR exists, update it; never regenerate it under a new name because the title changed.
- **Keep source control separate.** The application's current-state `docs/` hold implemented knowledge; change records, in `docs/changes/` or here, stay apart from them. A file in an untracked folder has no automatic revision history.
- **Keep identities stable.** A folder path or existing change slug can identify the change. For a large project, use a parent document linked to feature ECRs, not a forest of duplicate copies. Link the application baseline by repo/ref and actual path/commit; a relative path between unrelated roots is not a durable identifier.
- **Update in place.** Inspect current content and working changes, update the existing sections and preserve concurrent edits. In a Git-backed workspace, respect its branch, revision and publication rules; do not push merely because a file was saved. If filesystem access is unavailable, say so and return the content inline.
- **Keep diagram source editable,** and render and verify it with the available tools.

An example layout, for a workspace that keeps a folder per change; it is not a required schema:

```text
work/
├── app/                     # application's repository: code/tests/current docs
└── engineering/             # independent artifact workspace, optionally a Git repo
    ├── product/
    │   └── product-brief.md
    └── changes/
        └── async-exports/
            ├── ecr.md       # seven standard sections
            ├── design.md    # optional deeper RFC
            └── diagrams/
                ├── target-containers.mmd
                └── export-sequence.mmd
```

A `design` activity here reads `app/docs/architecture/containers.md` at the actual base revision and the ECR, then updates the ECR's `4. Solution design` with an accepted/proposed distinction and a link to `diagrams/target-containers.mmd`. The canonical implemented documentation changes only when an authorized implementation changes the application.

## Portable operations — semantics, not an invented API

- **Find:** locate change identity and current ECR, discover relevant PRD/RFC/diagrams, product feedback analyses, repo baseline and existing issue/PR; detect duplicates.
- **Read:** load exact authoritative content, known revision/status and related decisions before changing it.
- **Create:** when authorized and genuinely absent, use a stable human-readable title and the applicable artifact contract. Resolve provider keys and URLs from actual tool results.
- **Update:** preserve unrelated edits/accepted decisions, record material changes and reconcile conflicts against the freshest revision. For concurrent writers use actual provider version/ETag/Git head checks where supported.
- **Link:** preserve canonical targets, readers' access, relevant base revision, affected PRs and source citations.
- **Report:** give the actual verified path/URL/revision or explicitly state not persisted. Surface access/permission/attachment limits without pretending success.

The entry-point task still owns the requested engineering output, source edits and publication scope. Do not use document access as permission to modify issues/PRs, send notifications, merge, deploy, or provision accounts.

## Provider fidelity

Different backends have different capabilities. Do not claim uniform transactional writes, comments, revision history or embedded diagram rendering. Verify source storage and reviewer access separately using the [diagram lifecycle](../diagram-lifecycle.md). Filesystem storage needs an explicit durability strategy (prefer an existing Git-backed workspace for teams; otherwise report the absence of revisions). A path outside the app repo remains distinct even when it is on the same disk.

**No mandatory external service.** A local agent should be fully able to maintain an ECR and related Markdown/diagram files in a configured folder without creating an issue, project or remote document.
