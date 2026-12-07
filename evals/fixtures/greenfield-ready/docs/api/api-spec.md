# API specification: clinic booking

Status: accepted (2026-12-04). Contract: [openapi.yaml](openapi.yaml).

- **Auth:** bearer token from the identity provider; the role comes from the groups claim (ADR-0002).
- **Errors:** RFC 9457 problem details. 409 means the slot is held, booked or the hold expired.
- **Versioning:** additive changes only within 0.x; breaking changes need a new path prefix.
