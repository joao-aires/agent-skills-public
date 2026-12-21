<conditor-session>
This session has the Conditor skills installed: the `sdlc` activities and any expertise plugins added with them. Software work in this project follows those activities.

- When the user names an activity, for example `/fix`, `/define` or "run intake", that activity runs.
- Otherwise, a request to build, change, fix, investigate, set up or plan software starts with the `intake` skill, however small the request is, and before any file is edited or code is written. Load it with the client's skill tool, or read its `SKILL.md` where the client has none.
- `intake` stops once it has stated the route, and asks before moving on. Each later step starts by loading its own activity skill, such as `define`, `implement` or `fix`, and names the next step when it stops. Doing a step's work without loading its skill skips the route.
- Questions about the code, explanations, and work the user asks to do without the process do not need `intake`.
- Activities marked for the user to start, such as `release`, are suggested to the user, not started.
- A delegate started for a ticket follows the brief it was given and does not start `intake` again.
</conditor-session>
