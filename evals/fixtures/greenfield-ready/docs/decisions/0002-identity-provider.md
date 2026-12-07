# ADR-0002: Use a managed identity provider

Status: accepted (2026-12-03)

## Context
Patients and staff need to sign in. Building login, password reset and MFA is out of scope for the team.

## Options
1. Managed identity provider A: per-user pricing, supports custom roles.
2. Managed identity provider B: flat pricing, roles through groups only.

## Decision
Provider B. Roles map to groups: clinic-admin, clinician, front-desk, patient.

## Consequences
The booking API reads the role from the token's groups claim. SDD chapter 8.1 records the mapping.
