---
name: letsgo
description: >-
  Workflow that switches the sdlc process on for software meant to last: it writes a
  `.conditor.md` file for this folder, or for a parent folder that holds several repositories,
  and hands the work in progress on. `/letsgo off` switches it off again. Applies only when
  the user types it.
user-invocable: true
disable-model-invocation: true
metadata:
  kind: workflow
  domain: development
  phase: cross-phase
  scope: generic
  invocation: user
---

# Let's go: follow the process here

The `sdlc` activities are opt-in for each project. Until a folder is switched on, the session bootstrap leaves the agent to work without them, so a throwaway script or a quick page stays quick, and expertise skills still load whenever they fit. When the work becomes software someone will keep, maintain or release, the user types `/letsgo`. From then on, software work in that folder starts at `intake` and follows the route it states.

The switch is a file, `.conditor.md`. The bootstrap looks for the nearest one from the working folder up, so a file in a parent folder covers every repository under it, and a file that says `process: off` in a subfolder switches that subfolder off again. Only the user starts this workflow: an agent that thinks the work has become durable suggests `/letsgo` and never writes the file itself.

## At a glance

- **First:** look for a `.conditor.md` from the working folder up and say what it covers. Then ask the scope and where work records go, with a default for each, and wait for the answer. Skip the questions only when the user's message already answered them.
- **Produces:** the `.conditor.md` file.
- **Stops at:** the two questions, then the file written and what it covers.
- **Next:** Load the `whereami` skill when the project already has design documents, a plan or decisions to build on; otherwise load the `intake` skill with the work in progress as the request.

## Switch it on

1. **Find the nearest file.** When one already switches this folder on, say which folder it covers and go to step 5.
2. **Ask two things, in one message,** offer a default for each, and wait for the answer before writing anything:
   - **Scope.** The repository root by default, or the working folder when it is not a repository. A parent folder covers several repositories at once.
   - **Work records.** The tracker the project uses, if any. Without one, each work record goes in the repository folder [artifact homes](../artifacts/references/homes.md) names, such as `docs/issues/`; for a parent folder, say which folder holds records that span repositories.
3. **Write `.conditor.md`** at the root of the scope:

   ```markdown
   # Conditor

   process: on
   work records: docs/issues/ (no tracker)
   ```

   The `work records:` line sets the home of issue records only. ECRs, incident records and other documents keep their [usual homes](../artifacts/references/homes.md) unless the line names them too. `whereami` or `intake` later adds a `project record:` line that points to the [project record](../system/references/project-record.md).

   It is a project file. In a repository it is committed with the next change, so everyone who works there gets the same process.
4. **Say what changed.** New sessions in that folder start software work at `intake`. Clients that check on each message, such as Claude Code, OpenCode and Pi, follow the process from the next message; Cursor follows it from the next session.
5. **Hand off.** Which skill comes next depends on what already exists:
   - **A project record,** which the `project record:` line names: load the `intake` skill, which continues from it.
   - **Design documents, a plan, tickets or decisions made in this conversation:** load the [`whereami`](../whereami/SKILL.md) skill. It finds where the work stands and asks what is settled, so the route starts from there and not from the beginning.
   - **Little or nothing yet, or only some code:** load the `intake` skill with the work in progress as the request. The code is an input, recorded in the work record, not rebuilt. When the route needs foundations the project lacks, `intake` puts `setup` first.

## Switch it off

`/letsgo off` writes `process: off` in the nearest `.conditor.md`, or, to switch off one folder under a parent that is switched on, writes a `.conditor.md` with `process: off` in that folder. Deleting the file also switches the folder off. Work records and documents stay where they are. Say what is now off; the process stops from the next message or session.
