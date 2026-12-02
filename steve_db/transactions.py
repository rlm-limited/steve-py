"""
Transactions, read through SteVe's own `transaction` view (V1_0_5__update.sql),
which joins transaction_start with the latest transaction_stop.

Every OCPP transaction is here: app-started, RFID and local starts alike.
"""

from datetime import datetime, timezone
from typing import Any

from steve_db import metrics
from steve_db.database import ReadOnlyDatabase, in_list
from steve_db.models import Transaction, TransactionPage, TransactionQuery, TransactionStatus
from steve_db.time import naive_utc, utc

TRANSACTION_FROM = """
    FROM `transaction` t
    JOIN connector c ON c.connector_pk = t.connector_pk
"""

TRANSACTION_COLUMNS = """
    t.transaction_pk, c.charge_box_id, c.connector_id, t.id_tag,
    t.start_timestamp, t.start_value, t.stop_timestamp, t.stop_value, t.stop_reason
"""


def list_transactions(db: ReadOnlyDatabase, refids: list[str] | None, query: TransactionQuery) -> TransactionPage:
    """
    Transactions on the given chargers, newest first. `refids=None` means every
    charger; an empty list returns an empty page.

    Page N is `offset=(N-1)*limit`. Pass `max_id` (page 1's `newest_id`) to keep
    later pages stable while new transactions arrive; `newer` then says how many
    arrived since.
    """
    if refids is not None and not refids:
        return TransactionPage(total=0, limit=query.limit, offset=query.offset, items=[])

    where: list[str] = []
    params: dict[str, Any] = {}
    if refids is not None:
        placeholders, id_params = in_list("cb", refids)
        where.append(f"c.charge_box_id IN ({placeholders})")
        params.update(id_params)
    if query.start is not None:
        where.append("t.start_timestamp >= :start")
        params["start"] = naive_utc(query.start)
    if query.end is not None:
        where.append("t.start_timestamp < :end")
        params["end"] = naive_utc(query.end)
    if query.status is TransactionStatus.active:
        where.append("t.stop_timestamp IS NULL")
    elif query.status is TransactionStatus.stopped:
        where.append("t.stop_timestamp IS NOT NULL")
    where_sql = f"WHERE {' AND '.join(where)}" if where else ""

    # One scan for the total, the newest id and (when pinned) how many are newer.
    if query.max_id is not None:
        counts = db.fetch_one(
            f"""SELECT COALESCE(SUM(t.transaction_pk <= :max_id), 0) AS n,
                       COALESCE(SUM(t.transaction_pk > :max_id), 0) AS newer,
                       MAX(t.transaction_pk) AS newest
                {TRANSACTION_FROM} {where_sql}""",
            **params, max_id=query.max_id,
        )
        page_where = f"{where_sql} {'AND' if where else 'WHERE'} t.transaction_pk <= :max_id"
        params["max_id"] = query.max_id
    else:
        counts = db.fetch_one(
            f"SELECT COUNT(*) AS n, 0 AS newer, MAX(t.transaction_pk) AS newest {TRANSACTION_FROM} {where_sql}", **params
        )
        page_where = where_sql
    rows = db.fetch_all(
        f"""
        SELECT {TRANSACTION_COLUMNS} {TRANSACTION_FROM}
        {page_where}
        ORDER BY t.transaction_pk DESC
        LIMIT :limit OFFSET :offset
        """,
        **params,
        limit=query.limit,
        offset=query.offset,
    )
    return TransactionPage(
        total=int(counts["n"]) if counts else 0,
        limit=query.limit,
        offset=query.offset,
        items=[to_transaction(r) for r in rows],
        newest_id=int(counts["newest"]) if counts and counts["newest"] is not None else None,
        newer=int(counts["newer"]) if counts else 0,
    )


def get_transaction(db: ReadOnlyDatabase, transaction_pk: int) -> Transaction | None:
    row = db.fetch_one(
        f"SELECT {TRANSACTION_COLUMNS} {TRANSACTION_FROM} WHERE t.transaction_pk = :id", id=transaction_pk
    )
    return to_transaction(row) if row else None


def get_transactions(db: ReadOnlyDatabase, transaction_pks: list[int]) -> dict[int, Transaction]:
    """Several transactions by id, keyed by id. Missing ids are left out."""
    if not transaction_pks:
        return {}
    placeholders, params = in_list("tx", transaction_pks)
    rows = db.fetch_all(
        f"SELECT {TRANSACTION_COLUMNS} {TRANSACTION_FROM} WHERE t.transaction_pk IN ({placeholders})", **params
    )
    return {r["transaction_pk"]: to_transaction(r) for r in rows}


def to_transaction(row: dict[str, Any]) -> Transaction:
    started, stopped = utc(row["start_timestamp"]), utc(row["stop_timestamp"])
    start_wh = metrics.parse_number(row["start_value"])
    stop_wh = metrics.parse_number(row["stop_value"])
    end = stopped or datetime.now(timezone.utc)
    energy = None
    if stopped is not None and start_wh is not None and stop_wh is not None:
        energy = round(max(stop_wh - start_wh, 0.0) / 1000, 3)
    return Transaction(
        id=row["transaction_pk"],
        charger_id=row["charge_box_id"],
        connector_id=row["connector_id"],
        id_tag=row["id_tag"],
        status=TransactionStatus.stopped if stopped else TransactionStatus.active,
        started_at=started,
        stopped_at=stopped,
        duration_s=int((end - started).total_seconds()) if started else None,
        start_wh=start_wh,
        stop_wh=stop_wh,
        energy_kwh=energy,
        stop_reason=row["stop_reason"],
    )
