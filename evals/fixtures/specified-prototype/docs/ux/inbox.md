# Screen: request inbox (accepted)

Layout: page header "Requests", then one row per request: patient name, requested slot, status badge.
Data: `BookingRequest { id, patient, slot, status: "new" | "confirmed" | "declined" }`.
States: loading (three skeleton rows); empty ("No requests waiting. New requests appear here."); success (rows).
Status badge copy: New, Confirmed, Declined.
