# Status updates

Use this reference when `plan` reports progress to stakeholders: a weekly update, a milestone report or an answer to "where are we?". A status update tells the reader what changed, what is at risk and what they must decide. It is read in a minute and acted on.

## Build it from the records

Take the facts from the project plan, the tracker and the change records, not from memory. Each claim names its source: a milestone's readiness field, a ticket's state, a merged pull request, a test plan gate. Distinguish planned, in progress, done and verified; a merged change is not a released one.

## Shape

```markdown
## <Project or milestone>: status on <date>

**Overall:** on track | at risk | off track, in one sentence explaining why.

**Since last update:** what was delivered or decided, with links.

**Next:** what will be done before the next update, and by whom.

**Risks and blockers:** each with its effect, owner and what would resolve it.

**Decisions needed:** each with the options, a recommendation and the date it is needed by.
```

Keep it short. Link detail instead of copying it. Leave out sections with nothing in them rather than writing "none" under every heading, except for decisions needed: say explicitly when none are needed.

## Write it well

- **Lead with the change.** The reader already knows the project; tell them what is different since the last update.
- **"At risk" names the risk.** Say what might slip, by how much, and what is being done. An unexplained status color is not information.
- **Report against the milestone,** using its exit criteria, so progress means outcomes, not activity.
- **Ask for decisions directly,** with a date. A risk that needs someone else to act is a decision request, not a risk line.
- **Keep the audience in mind.** Engineers want links and specifics; sponsors want outcome, risk and decisions. Write one update per audience when they differ.

## Common failures

- A list of activities ("worked on X") with no outcome or change.
- Green status until the week before the date.
- Claims with no source, so nobody can check them.
- Decisions buried in the risks section.
