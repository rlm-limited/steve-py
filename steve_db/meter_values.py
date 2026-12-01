"""
Meter readings from SteVe's `connector_meter_value` table.

`latest_readings` serves live views: it reads only the newest reading of each
measurand (and phase) for many transactions in one query, instead of loading
every reading of every transaction.
"""

from collections import defaultdict

from steve_db import metrics
from steve_db.database import ReadOnlyDatabase, in_list
from steve_db.models import Readings, Transaction, TransactionMetrics, TransactionStatus
from steve_db.time import utc
from steve_db.transactions import get_transaction, get_transactions


def latest_readings(db: ReadOnlyDatabase, transaction_pks: list[int]) -> dict[int, Readings]:
    """
    The latest power, current, voltage, SoC and energy delivered for each
    transaction, keyed by transaction id. Transactions with no readings get an
    empty `Readings` (energy is still worked out from the start/stop values).
    """
    if not transaction_pks:
        return {}
    transactions = get_transactions(db, transaction_pks)
    placeholders, params = in_list("tx", transactions.keys()) if transactions else ("", {})
    rows = []
    if transactions:
        # Newest timestamp per (transaction, measurand, phase), then the rows at it.
        # COALESCE: measurand and phase are often NULL, and NULL never equals NULL.
        rows = db.fetch_all(
            f"""
            SELECT mv.transaction_pk, mv.value_timestamp, mv.value, mv.measurand, mv.unit, mv.phase
            FROM connector_meter_value mv
            JOIN (
                SELECT transaction_pk, COALESCE(measurand, '') AS m, COALESCE(phase, '') AS p,
                       MAX(value_timestamp) AS ts
                FROM connector_meter_value
                WHERE transaction_pk IN ({placeholders})
                GROUP BY transaction_pk, COALESCE(measurand, ''), COALESCE(phase, '')
            ) newest
              ON newest.transaction_pk = mv.transaction_pk
             AND newest.m = COALESCE(mv.measurand, '')
             AND newest.p = COALESCE(mv.phase, '')
             AND newest.ts = mv.value_timestamp
            """,
            **params,
        )
    by_tx: dict[int, list[dict]] = defaultdict(list)
    for r in rows:
        r["value_timestamp"] = utc(r["value_timestamp"])
        by_tx[r["transaction_pk"]].append(r)

    out: dict[int, Readings] = {}
    for pk, tx in transactions.items():
        summary = _summarise(tx, by_tx.get(pk, []), include_series=False)
        out[pk] = Readings(energy_kwh=summary["energy_kwh"], **summary["latest"])
    return out


def transaction_metrics(
    db: ReadOnlyDatabase, transaction_pk: int, include_series: bool = False
) -> TransactionMetrics | None:
    """Every reading of one transaction, summarised (and optionally as a time series)."""
    tx = get_transaction(db, transaction_pk)
    if tx is None:
        return None
    readings = db.fetch_all(
        """
        SELECT value_timestamp, value, measurand, unit, phase, reading_context
        FROM connector_meter_value
        WHERE transaction_pk = :id
        ORDER BY value_timestamp
        """,
        id=transaction_pk,
    )
    for r in readings:
        r["value_timestamp"] = utc(r["value_timestamp"])
    summary = _summarise(tx, readings, include_series=include_series)
    latest = summary.pop("latest")
    return TransactionMetrics(
        transaction=tx, latest=Readings(energy_kwh=summary["energy_kwh"], **latest), **summary
    )


def _summarise(tx: Transaction, rows: list[dict], include_series: bool) -> dict:
    return metrics.summarise(
        rows,
        start_wh=tx.start_wh,
        stop_wh=tx.stop_wh,
        stopped=tx.status is TransactionStatus.stopped,
        include_series=include_series,
    )
