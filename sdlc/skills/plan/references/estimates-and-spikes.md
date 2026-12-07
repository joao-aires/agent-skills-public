# Estimates and spikes

Use this reference when `plan` needs to size work for sequencing or a forecast, or when work is too uncertain to size. An estimate is a range with its assumptions, used to make a decision. It is not a promise.

## Estimate only what a decision needs

Ask what the estimate is for before giving one: choosing between two options, fitting a milestone, or telling a stakeholder when to expect something. The decision sets the precision. Ordering a backlog needs relative sizes; a commitment to a date needs a range with a confidence and its assumptions.

## Give ranges with assumptions

- **Break it down first.** Estimate the slices or tickets, not the milestone as a whole. Large items hide most of the error.
- **Use a range,** such as "3 to 6 days", and say what moves it toward either end.
- **State the assumptions:** accepted requirements and design, available people and access, no change to a named dependency. When an assumption fails, the estimate is reopened, not missed.
- **Compare with history.** When the project has records of similar work, use them before intuition. Say when no comparable work exists.
- **Separate effort from elapsed time.** Waiting for reviews, access or other teams often dominates; name it.

A team that uses story points or another relative unit keeps it; do not convert it to days unless a forecast needs that, and then say how.

## Use a spike when uncertainty blocks the estimate

A spike is a time-boxed investigation that answers one question so that work can be sized or a design chosen. Write it as a ticket with:

- **The question,** such as "Can the provider's API page through 100,000 records within the rate limit?"
- **The time box,** such as one day.
- **The output:** the answer, the evidence and the effect on the estimate or design, recorded in the ticket or a [research report](../../artifacts/references/types/research-report.md).

Spike code is disposable evidence, labelled as such. It is not the first slice of production work. When the time box ends without an answer, report what was learned and decide whether another box is worth it.

## Common failures

- A single number given as if it were certain.
- Estimating work whose requirements or design are still open, without saying so.
- A spike with no question or no time box, which becomes unplanned implementation.
- Treating an estimate as a deadline after its assumptions changed.
