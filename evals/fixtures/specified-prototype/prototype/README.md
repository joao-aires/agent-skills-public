# Clinic booking prototype

Status: accepted (revision 1, 2026-03-02)

## Journeys covered
J1 Triage booking requests: open the inbox and scan requests by status. Out: opening a request,
confirming and declining, which come in the next slice.

## How to run it
Open `index.html` from disk; no build step or network. The catalogue is `design-system.html`.

## Screens and states
Request inbox (`prototypes/inbox.html`): success with three requests, one per status.
Loading and empty states are specified in `docs/ux/inbox.md` and not yet built.

## Questions for the user
1. Can you tell the three statuses apart at a glance?

## Feedback and revisions
Revision 1: first version; no feedback yet. Principles are in `principles.md`.

## Limits
Made-up data from `assets/mock-data.js`; nothing persists, and keyboard behaviour is unchecked.

## Sources
| Section | Source |
| --- | --- |
| Journeys covered | `docs/prd.md` J1 |
| How to run it | Not applicable; it describes this folder |
| Screens and states | `docs/ux/inbox.md` |
| Questions for the user | Open decision from the first review |
| Feedback and revisions | Review notes in this record |
| Limits | Project evidence: the mock data and no runtime checks |
