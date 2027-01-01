# How Shiftnote works

Nurses write a handover note at the end of a shift. The next shift reads it and ticks each item.

## Pieces

- A web app (TypeScript, React) used on a shared tablet at the nurses' station.
- A small API (Python, FastAPI) with PostgreSQL. It owns notes, items and who ticked what.
- The web app talks only to the API. There is no other client.

## Data

A clinic has wards. A ward has shifts. A note belongs to one shift and has items. An item is open or done, with the person and time.

## Why PostgreSQL

The clinic wants to look back over months of notes, and the ward manager already reports from SQL. We looked at a document store and dropped it for that reason.

## Not decided

What the tablet does when the network drops.
