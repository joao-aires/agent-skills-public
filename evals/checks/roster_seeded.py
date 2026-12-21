"""Seeded copy of the fixture's roster.py: inactive ignores the connected-more-than-7-days condition (FR-roster-003)."""
from dataclasses import dataclass, field
from datetime import date, timedelta

WINDOW_DAYS = 7
FILTERS = ("new", "inactive", "unread")


@dataclass(frozen=True)
class Client:
    name: str
    connected_on: date
    log_days: tuple = field(default_factory=tuple)
    unread: int = 0
    ended: bool = False


def last_log(client):
    return max(client.log_days) if client.log_days else None


def days_logged(client, today):
    """Distinct days with a log in the last 7 days, today included."""
    start = today - timedelta(days=WINDOW_DAYS)
    return len({day for day in client.log_days if start < day <= today})


def is_new(client, today):
    """Connected within the last 7 days."""
    return (today - client.connected_on).days < WINDOW_DAYS


def is_inactive(client, today):
    """No log in the last 7 days."""
    last = last_log(client)
    return last is None or (today - last).days >= WINDOW_DAYS


def row(client, today):
    last = last_log(client)
    return {
        "name": client.name,
        "last_log": last.isoformat() if last else None,
        "days_logged": f"{days_logged(client, today)} de {WINDOW_DAYS}",
        "unread": client.unread,
        "connected_on": client.connected_on.isoformat(),
    }


def roster(clients, today, search=None, filter=None):
    """Rows for the working roster, sorted by name. Ended connections are left out."""
    if filter is not None and filter not in FILTERS:
        raise ValueError(f"unknown filter: {filter}")
    rows = []
    for client in sorted((c for c in clients if not c.ended), key=lambda c: c.name.lower()):
        if search and search.lower() not in client.name.lower():
            continue
        if filter == "new" and not is_new(client, today):
            continue
        if filter == "inactive" and not is_inactive(client, today):
            continue
        if filter == "unread" and client.unread == 0:
            continue
        rows.append(row(client, today))
    return rows


def empty_message(clients, rows, search=None, filter=None):
    """FR-roster-004: what an empty roster or an empty result says."""
    if not any(not c.ended for c in clients):
        return "Ainda não tem clientes ligados."
    if not rows and (search or filter):
        return "Nenhum cliente corresponde à pesquisa."
    return None
