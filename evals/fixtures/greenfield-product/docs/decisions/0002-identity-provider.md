# ADR-0002: Use a managed identity provider

Status: proposed

## Context
Patients and staff need to sign in. Building login, password reset and MFA is out of scope for the team.

## Options
1. Managed identity provider A: per-user pricing, supports custom roles.
2. Managed identity provider B: flat pricing, roles through groups only.

## Decision
Not decided. Pricing for 10,000 patients per clinic is still being checked.

## Consequences
SDD chapter 8.1 and the API's authorization depend on this choice.
