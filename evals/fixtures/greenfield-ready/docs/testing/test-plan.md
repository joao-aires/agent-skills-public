# Test plan: clinic booking

Status: accepted (2026-12-05)

## Levels
- Unit tests for hold expiry and cancellation rules.
- API tests against a real PostgreSQL for every operation in the API specification, including the
  409, 403 and 422 responses.
- A concurrency test: 50 parallel booking attempts on one slot produce exactly one booking.

## M0 exit gates
- All API and concurrency tests pass in CI.
- The SRS chapter 3.1 acceptance checks pass in staging.
- QR-01 measured in staging with a mobile network profile.
