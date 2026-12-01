"""
Chargers and connector status, from SteVe's `charge_box`, `connector` and
`connector_status` tables.

SQL is written against steve_mp's schema (src/main/resources/db/migration,
up to V1_1_1).
"""

from datetime import datetime, timedelta, timezone
from typing import Any

from steve_db.database import ReadOnlyDatabase, in_list
from steve_db.models import Charger, Connector
from steve_db.time import utc

# Overall charger status, most important first. A None label means "use the
# connector's own status" (e.g. Preparing, SuspendedEV).
STATUS_PRIORITY: list[tuple[set[str], str | None]] = [
    ({"Faulted"}, "Faulted"),
    ({"Charging"}, "Charging"),
    ({"Preparing", "SuspendedEV", "SuspendedEVSE", "Finishing", "Reserved"}, None),
    ({"Available"}, "Available"),
    ({"Unavailable"}, "Unavailable"),
]


def list_chargers(
    db: ReadOnlyDatabase, refids: list[str] | None = None, online_after: timedelta = timedelta(seconds=600)
) -> list[Charger]:
    """
    Chargers with their connectors and active transaction count.

    `refids=None` returns every charger SteVe knows; an empty list returns none.
    """
    if refids is not None and not refids:
        return []
    cond, params = _ids_condition("cb.charge_box_id", refids)
    rows = db.fetch_all(
        f"""
        SELECT cb.charge_box_id, cb.description, cb.charge_point_vendor, cb.charge_point_model,
               cb.fw_version, cb.last_heartbeat_timestamp, a.city
        FROM charge_box cb
        LEFT JOIN address a ON a.address_pk = cb.address_pk
        WHERE {cond}
        ORDER BY cb.charge_box_id
        """,
        **params,
    )
    connectors = connector_statuses(db, refids)
    active = active_transaction_counts(db, refids)
    now = datetime.now(timezone.utc)
    chargers = []
    for r in rows:
        heartbeat = utc(r["last_heartbeat_timestamp"])
        own = connectors.get(r["charge_box_id"], [])
        chargers.append(
            Charger(
                id=r["charge_box_id"],
                name=(r["description"] or "").strip() or r["charge_box_id"],
                vendor=r["charge_point_vendor"],
                model=r["charge_point_model"],
                firmware=r["fw_version"],
                last_heartbeat=heartbeat,
                online=heartbeat is not None and now - heartbeat <= online_after,
                status=overall_status(own),
                connectors=own,
                active_transactions=active.get(r["charge_box_id"], 0),
                city=r["city"],
            )
        )
    return chargers


def connector_statuses(db: ReadOnlyDatabase, refids: list[str] | None = None) -> dict[str, list[Connector]]:
    """Latest status of each connector, per charger."""
    if refids is not None and not refids:
        return {}
    cond, params = _ids_condition("c.charge_box_id", refids)
    rows = db.fetch_all(
        f"""
        SELECT c.charge_box_id, c.connector_id, cs.status, cs.error_code, cs.status_timestamp,
               EXISTS (
                   SELECT 1 FROM transaction_start ts
                   LEFT JOIN transaction_stop tst ON tst.transaction_pk = ts.transaction_pk
                   WHERE ts.connector_pk = c.connector_pk AND tst.transaction_pk IS NULL
               ) AS in_transaction
        FROM connector c
        LEFT JOIN connector_status cs
               ON cs.connector_pk = c.connector_pk
              AND cs.status_timestamp = (
                    SELECT MAX(s.status_timestamp) FROM connector_status s
                    WHERE s.connector_pk = c.connector_pk)
        WHERE {cond}
        ORDER BY c.charge_box_id, c.connector_id
        """,
        **params,
    )
    # SteVe stores status times to the second and the table has no row id, so
    # several statuses can share the latest timestamp (e.g. Preparing and
    # Charging sent within one second). Group them and pick one deliberately.
    tied: dict[tuple[str, int], list[dict]] = {}
    for r in rows:
        tied.setdefault((r["charge_box_id"], r["connector_id"]), []).append(r)
    out: dict[str, list[Connector]] = {}
    for (cb, connector_id), candidates in tied.items():
        best = pick_status(candidates, in_transaction=bool(candidates[0]["in_transaction"]))
        out.setdefault(cb, []).append(
            Connector(
                connector_id=connector_id,
                status=best["status"],
                error_code=best["error_code"],
                status_at=utc(best["status_timestamp"]),
            )
        )
    return out


# Tie-break order for statuses sharing the latest timestamp (earlier wins).
_WHILE_CHARGING = ["Faulted", "Charging", "SuspendedEV", "SuspendedEVSE", "Preparing", "Finishing", "Available"]
_WHILE_IDLE = ["Faulted", "Available", "Finishing", "Unavailable", "Reserved", "Preparing", "SuspendedEV",
               "SuspendedEVSE", "Charging"]


def pick_status(rows: list[dict], in_transaction: bool) -> dict:
    """
    One of several status rows with the same timestamp. Faulted always wins;
    otherwise an open transaction on the connector favours in-use states, and
    no transaction favours Available.
    """
    if len(rows) == 1:
        return rows[0]
    order = _WHILE_CHARGING if in_transaction else _WHILE_IDLE
    rank = {status: i for i, status in enumerate(order)}
    return min(rows, key=lambda r: rank.get(r["status"], len(order)))


def active_transaction_counts(db: ReadOnlyDatabase, refids: list[str] | None = None) -> dict[str, int]:
    """Transactions with no stop recorded, per charger."""
    if refids is not None and not refids:
        return {}
    cond, params = _ids_condition("c.charge_box_id", refids)
    rows = db.fetch_all(
        f"""
        SELECT c.charge_box_id, COUNT(*) AS n
        FROM transaction_start ts
        JOIN connector c ON c.connector_pk = ts.connector_pk
        LEFT JOIN transaction_stop tst ON tst.transaction_pk = ts.transaction_pk
        WHERE tst.transaction_pk IS NULL AND {cond}
        GROUP BY c.charge_box_id
        """,
        **params,
    )
    return {r["charge_box_id"]: int(r["n"]) for r in rows}


def overall_status(connectors: list[Connector]) -> str | None:
    """The most important state among the real connectors (connector 0 is the charger itself)."""
    real = [c for c in connectors if c.connector_id != 0] or connectors
    statuses = {c.status for c in real if c.status}
    for candidates, label in STATUS_PRIORITY:
        hit = statuses & candidates
        if hit:
            return label or sorted(hit)[0]
    return None


def _ids_condition(column: str, refids: list[str] | None) -> tuple[str, dict[str, Any]]:
    """A SQL condition limiting `column` to `refids`; always true when refids is None."""
    if refids is None:
        return "1 = 1", {}
    placeholders, params = in_list("cb", refids)
    return f"{column} IN ({placeholders})", params
