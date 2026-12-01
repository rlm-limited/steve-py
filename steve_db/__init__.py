"""
Read-only access to the SteVe database.

    from steve_db import SteveDB
    db = SteveDB("mysql+pymysql://ev_ro:...@replica:3306/stevedb")
    db.chargers(["CP-1", "CP-2"])
    db.transactions(["CP-1"], TransactionQuery(status=TransactionStatus.active))
    db.latest_readings([1201, 1202])

Every read that takes `refids` (charge box ids) treats None as "all chargers"
and an empty list as "none", so callers can pass a caller's allowed chargers
straight through without leaking anything when they have none.

Never writes: commands to chargers go through the REST API (steve_sdk).
Requires the `db` extra: `pip install steve-py[db]`.
"""

from datetime import timedelta

from steve_db import chargers as _chargers
from steve_db import meter_values as _meter_values
from steve_db import transactions as _transactions
from steve_db.database import ReadOnlyDatabase
from steve_db.models import (
    Charger,
    Connector,
    Health,
    Readings,
    SeriesPoint,
    Transaction,
    TransactionMetrics,
    TransactionPage,
    TransactionQuery,
    TransactionStatus,
)
from steve_db.time import utc

__all__ = [
    "SteveDB",
    "ReadOnlyDatabase",
    "Charger",
    "Connector",
    "Health",
    "Readings",
    "SeriesPoint",
    "Transaction",
    "TransactionMetrics",
    "TransactionPage",
    "TransactionQuery",
    "TransactionStatus",
]


class SteveDB:
    def __init__(self, url_or_db: str | ReadOnlyDatabase, online_after_seconds: int = 600) -> None:
        self.db = url_or_db if isinstance(url_or_db, ReadOnlyDatabase) else ReadOnlyDatabase(url_or_db)
        self.online_after = timedelta(seconds=online_after_seconds)

    # chargers

    def chargers(self, refids: list[str] | None = None) -> list[Charger]:
        return _chargers.list_chargers(self.db, refids, self.online_after)

    def charger(self, refid: str) -> Charger | None:
        found = self.chargers([refid])
        return found[0] if found else None

    # transactions

    def transactions(self, refids: list[str] | None, query: TransactionQuery | None = None) -> TransactionPage:
        return _transactions.list_transactions(self.db, refids, query or TransactionQuery())

    def transaction(self, transaction_pk: int) -> Transaction | None:
        return _transactions.get_transaction(self.db, transaction_pk)

    # meter values

    def latest_readings(self, transaction_pks: list[int]) -> dict[int, Readings]:
        return _meter_values.latest_readings(self.db, transaction_pks)

    def transaction_metrics(self, transaction_pk: int, include_series: bool = False) -> TransactionMetrics | None:
        return _meter_values.transaction_metrics(self.db, transaction_pk, include_series)

    # health

    def health(self) -> Health:
        self.db.ping()
        latest = (
            self.db.fetch_one(
                """
                SELECT (SELECT MAX(last_heartbeat_timestamp) FROM charge_box) AS heartbeat,
                       (SELECT MAX(status_timestamp) FROM connector_status) AS status,
                       (SELECT MAX(event_timestamp) FROM transaction_start) AS txn
                """
            )
            or {}
        )
        stamps = [utc(v) for v in latest.values() if v is not None]
        return Health(db="ok", replica_lag_s=self.db.replica_lag_seconds(), data_as_of=max(stamps) if stamps else None)
