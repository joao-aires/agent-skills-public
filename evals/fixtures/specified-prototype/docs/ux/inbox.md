# Screen: request inbox (accepted)

Layout: page header "Requests", then one row per request: patient name, requested slot, status badge.
Data: `BookingRequest { id, patient, slot, status: "new" | "confirmed" | "declined" }`.
States: loading (three skeleton rows); empty ("No requests waiting. New requests appear here."); success (rows).
Status badge copy: New, Confirmed, Declined.

## Sources
| Section | Source |
| --- | --- |
| Screen | `docs/prd.md` J1; WCAG 2.2 for status shown by more than colour |
