"""
Read-only access to the SteVe MariaDB.

Writes are blocked three times over:
  1. the database user should have SELECT only;
  2. every connection starts read-only (`tx_read_only = 1`), so even a
     mis-granted user cannot write through this package;
  3. this class only offers fetch methods — there is no execute or commit.

Every connection also sets `time_zone = '+00:00'`. MariaDB stores TIMESTAMP
columns in UTC and converts them to the session time zone on read, so every
datetime returned here is UTC regardless of the server's setting.

Point it at a replica, so reporting never loads the database serving chargers.
"""

from collections.abc import Iterable
from typing import Any

from sqlalchemy import create_engine, text
from sqlalchemy.engine import Engine


class ReadOnlyDatabase:
    def __init__(self, url: str, pool_size: int = 5) -> None:
        self._engine: Engine = create_engine(
            url,
            pool_pre_ping=True,
            pool_recycle=1800,
            pool_size=pool_size,
            max_overflow=5,
            connect_args={
                # One statement: PyMySQL runs init_command without multi-statement support.
                "init_command": "SET time_zone = '+00:00', tx_read_only = 1",
                "connect_timeout": 5,
                "read_timeout": 30,
            },
        )

    def fetch_all(self, sql: str, **params: Any) -> list[dict[str, Any]]:
        with self._engine.connect() as conn:
            return [dict(row) for row in conn.execute(text(sql), params).mappings()]

    def fetch_one(self, sql: str, **params: Any) -> dict[str, Any] | None:
        with self._engine.connect() as conn:
            row = conn.execute(text(sql), params).mappings().first()
            return dict(row) if row is not None else None

    def ping(self) -> bool:
        return self.fetch_one("SELECT 1 AS ok") is not None

    def replica_lag_seconds(self) -> int | None:
        """Seconds_Behind_Master, or None if this is not a replica or the user lacks rights."""
        try:
            row = self.fetch_one("SHOW SLAVE STATUS")
        except Exception:
            return None
        if not row:
            return None
        lag = row.get("Seconds_Behind_Master")
        return int(lag) if lag is not None else None

    def dispose(self) -> None:
        self._engine.dispose()


def in_list(name: str, values: Iterable[Any]) -> tuple[str, dict[str, Any]]:
    """
    An `IN (...)` placeholder list and its parameters, e.g.
    in_list("cb", ["A", "B"]) -> (":cb0, :cb1", {"cb0": "A", "cb1": "B"}).

    Callers must not pass an empty list; check for it first (an empty IN is invalid SQL).
    """
    params = {f"{name}{i}": v for i, v in enumerate(values)}
    return ", ".join(f":{k}" for k in params), params
