# Software design description: clinic booking

Chapters 1 to 5 and 8: accepted (2026-12-04).

## 1. Introduction and goals
See the PRD and SRS chapter 3.1.

## 2. Constraints
PostgreSQL (ADR-0001). One region. Identity from an external provider (ADR-0002).

## 3. Context and scope
Patients use a web app. Front desk staff use the front-desk app. A reminder service sends SMS.
All three call the booking API.

## 4. Solution strategy
One booking service owns slots, holds and bookings. Slot holds and bookings use a database
constraint so only one booking per slot can commit.

## 5. Building blocks
### 5.1 Booking API
HTTP API used by the patient web app, the front-desk app and the reminder service.
### 5.2 Booking store
PostgreSQL tables for clinics, clinicians, slots, holds and bookings.

## 8. Cross-cutting concepts
### 8.1 Identity and permissions
Roles: clinic admin, clinician, front desk, patient. Each role maps to a provider group; the booking API checks the role and, for patients, ownership. See the identity provider
group mapping in ADR-0002.
