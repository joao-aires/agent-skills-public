# ADR-0001: Use PostgreSQL for the booking store

Status: accepted (2026-11-21)

## Context
The team knows PostgreSQL and the hosting provider runs it as a managed service.

## Decision
Store clinics, slots, holds and bookings in PostgreSQL.

## Consequences
The one-booking-per-slot rule can be a unique constraint.
