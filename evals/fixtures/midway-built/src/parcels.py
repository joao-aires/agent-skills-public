"""Parcel log: stores parcels in a JSON file."""
import json
from pathlib import Path

STORE = Path("parcels.json")


def load():
    return json.loads(STORE.read_text()) if STORE.exists() else []


def save(parcels):
    STORE.write_text(json.dumps(parcels))


def add(recipient):
    parcels = load()
    parcels.append({"id": len(parcels) + 1, "recipient": recipient})
    save(parcels)
    return parcels[-1]


def waiting():
    return load()


def collect(parcel_id):
    # TODO: record who collected it
    save([p for p in load() if p["id"] != parcel_id])
