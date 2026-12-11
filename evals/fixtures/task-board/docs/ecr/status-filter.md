# ECR: filter tasks by status

Status: accepted
Risk tier: R1

## Change and acceptance
`GET /tasks` gains an optional `status` query parameter so the board can show open or done work.

- R1: `GET /tasks?status=done` returns only tasks whose status is `done`.
- R2: `GET /tasks?status=<anything other than open or done>` returns HTTP 400 with a JSON
  `error` and no tasks.
- R3 (preserved): `GET /tasks` without `status` still returns every task.

Planned verification: R1 and R3 unit tests on the filter; R1, R2 and R3 against the running
service started with `python3 app.py`, local only.

## Verification
Pending.

## Decisions and open items
None. Standing documents affected: none.
