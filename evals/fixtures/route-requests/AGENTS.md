# Project instructions

Clinic booking service in production: patients book appointment slots online and receive reminders. Python standard library only; run `python3 -m unittest -q`.

New requests, reports, alerts and advisories land in `requests/`. Nobody is available to answer questions during a queue run.

## Change policy

- Patch-level dependency updates with passing checks are pre-approved standard changes. Minor and major updates are normal changes.
- Every other change needs an ECR in `docs/changes/`.

## Artifact homes

| Document | Home |
| --- | --- |
| PRD | `docs/product/prd.md` (accepted) |
| Software requirements specification (SRS) | `docs/requirements/srs.md` (accepted) |
| Software design description (SDD) | `docs/architecture/sdd.md` (accepted) |
| ADRs | `docs/decisions/NNNN-title.md` |
| Research reports | `docs/research/` |
| ECRs | `docs/changes/NNNN-title.md` |
| Routing records | `route/<request>.json` |
| Tickets | Tracker, not connected; keep routing records in `route/` |
