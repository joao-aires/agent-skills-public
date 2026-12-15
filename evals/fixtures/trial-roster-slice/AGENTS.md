# Project instructions

The practitioner platform: a web workspace for independent nutritionists. This repository holds the M1
roster slice of the backend (component `api`, type backend). Python 3 standard library only.

- Test: `python3 -m unittest discover -s backend/tests -q`.
- Each change has an ECR in `docs/changes/<change>/ecr.md`. Risk tier R1 and above needs a review from a
  context that did not write the change before merge.
- Ticket status lives in the ticket index in `docs/plan/project-plan.md` (no tracker yet).
- Do not deploy or push; there is no remote. Never use real personal data.

| Document | Home |
| --- | --- |
| SRS | `docs/requirements/srs.md` |
| UX/UI design specification | `docs/design/ux-spec.md` |
| Project plan and ticket index | `docs/plan/project-plan.md` |
| Change records (ECRs) | `docs/changes/<change>/ecr.md` |
