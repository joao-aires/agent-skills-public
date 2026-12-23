# Parcel log design

- Parcels are stored in SQLite, in `parcels.db`.
- `add` records a parcel, `collect` marks it collected, `list` shows what is waiting.
- Deleting is not allowed: the desk needs the full history when a parcel goes missing.
