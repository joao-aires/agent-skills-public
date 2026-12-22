<conditor-session>
The Conditor skills are installed: the `sdlc` activities and any expertise plugins added with them. A `.conditor.md` file switches this folder on, so software work here follows them.

- When the user names an activity, for example `/fix` or "run intake", that activity runs.
- An active production incident, such as a service that is down or degraded now, starts with `run-incident-response`.
- Otherwise, a request to build, change, fix, investigate, set up or plan software starts with the `intake` skill, however small the request is, and before any file is edited or code is written. So does each work item a spike or review hands back. Load it with the client's skill tool, or read its `SKILL.md`.
- `intake` stops once it has stated the route and opened the work record, a file such as the ECR or issue with a `Route:` line under its title, in the repository when there is no tracker, and asks before moving on. Each later step starts by loading its own activity skill, such as the `define`, `implement`, `fix`, `test` or `review` skill, and doing what its "At a glance" block says first; it stops where that block says. Running the tests is not the `test` step and reading the diff is not the `review` step: doing a step's work without loading its skill skips the route.
- A step that asks waits for the user. If the question tool is missing or its question is cancelled, ask in the reply and end the turn: a cancelled question is not an answer.
- Each step after `intake` runs its own expertise search before writing code or a document: subjects from the work record's `Profile:` line and the step's own work, searched with `sh "{{SKILL_SEARCH}}" <words>` across every installed plugin. It loads the listed skills that fit, shows that list and fills its own line under `## Expertise by step` in the work record.
- Questions about the code, explanations, and work the user asks to do without the process do not need `intake`.
- Activities marked for the user to start, such as `release`, are suggested to the user, not started.
- A delegate started for a ticket follows the brief it was given and does not start `intake` again.
</conditor-session>

<conditor-turn>
Conditor: if this turn continues routed work, read the work record's `Route:` line, load the current step's skill, do its First item and expertise search, fill its `## Expertise by step` line, stop where it says.
</conditor-turn>

<conditor-dormant>
Conditor's `sdlc` activities are installed, but no `.conditor.md` file switches them on for this folder. Work here without them: do not start `intake` or a route on your own. Expertise skills still load whenever they fit.

- When the user names an activity, for example `/fix` or "run intake", that activity runs for that request.
- When the work starts to look like software meant to last, for example the user wants to keep, maintain, release or share it, or it grows past a one-off script or page, suggest once, at a natural pause, that they type `/letsgo` to follow the full process here. Don't repeat it after they decline, and don't write `.conditor.md` yourself.
</conditor-dormant>
