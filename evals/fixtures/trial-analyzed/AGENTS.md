# Project instructions

A web workspace for independent nutritionists (the practitioner platform). The product direction is in
[docs/product/practitioner-platform-direction.md](docs/product/practitioner-platform-direction.md). The PRD,
the SRS for M1 and the stack decision (ADR 0001) are accepted. No design documents or code exist yet.

## Components

| Component | Type | Platform / constraints |
| --- | --- | --- |
| web | frontend | Browser app for practitioners; all UI text in European Portuguese |
| api | backend | Practitioner API and the client-data boundary; personal health-adjacent data under GDPR, EU region |

## Artifact homes

| Document | Home |
| --- | --- |
| Product direction, PRD | `docs/product/` |
| SRS | `docs/requirements/srs.md` |
| SDD and data model | `docs/architecture/` |
| ADRs | `docs/decisions/NNNN-title.md` |
| UX/UI design specification and prototypes | `docs/design/` |
| API specifications and contract probes | `docs/api/` |
| Security and privacy design | `docs/security/` |
| Test plan | `docs/testing/test-plan.md` |
| Project plan and ticket index (no tracker yet) | `docs/plan/project-plan.md` |
| Change records (ECRs) | `docs/changes/<change>/ecr.md` |
| Code | `backend/`, `frontend/` (not created yet) |

Never use real personal data outside production.
