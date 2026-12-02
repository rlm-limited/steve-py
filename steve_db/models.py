"""Result types returned by steve_db. All datetimes are UTC; energy is kWh, power kW."""

from datetime import datetime
from enum import Enum

from pydantic import BaseModel


class TransactionStatus(str, Enum):
    all = "all"
    active = "active"
    stopped = "stopped"


class Connector(BaseModel):
    connector_id: int  # 0 is the charger as a whole
    status: str | None = None  # latest OCPP StatusNotification status
    error_code: str | None = None
    status_at: datetime | None = None


class Charger(BaseModel):
    id: str  # OCPP charge box id
    name: str  # SteVe description, falls back to id
    vendor: str | None = None
    model: str | None = None
    firmware: str | None = None
    last_heartbeat: datetime | None = None
    online: bool = False  # heartbeat within `online_after_seconds`
    # Overall OCPP status from the real connectors: Faulted > Charging > in use
    # (Preparing, Suspended*, Finishing) > Available > Unavailable.
    status: str | None = None
    connectors: list[Connector] = []
    active_transactions: int = 0
    city: str | None = None


class Transaction(BaseModel):
    id: int  # SteVe transaction_pk, the OCPP transactionId
    charger_id: str
    connector_id: int
    id_tag: str
    status: TransactionStatus
    started_at: datetime | None = None
    stopped_at: datetime | None = None
    duration_s: int | None = None
    start_wh: float | None = None
    stop_wh: float | None = None
    energy_kwh: float | None = None  # null while charging; see Readings for live energy
    stop_reason: str | None = None


class TransactionQuery(BaseModel):
    start: datetime | None = None  # started at or after
    end: datetime | None = None  # started before
    status: TransactionStatus = TransactionStatus.all
    limit: int = 50
    offset: int = 0
    # Pin the result to transactions up to this id, so pages do not shift while
    # new transactions arrive. Take it from `TransactionPage.newest_id` of page 1.
    max_id: int | None = None


class TransactionPage(BaseModel):
    total: int  # matching transactions (up to max_id when pinned)
    limit: int
    offset: int
    items: list[Transaction]
    newest_id: int | None = None  # newest matching transaction id, ignoring max_id
    newer: int = 0  # matching transactions newer than max_id (0 when not pinned)


class Readings(BaseModel):
    """The latest meter readings of one transaction."""

    at: datetime | None = None  # newest reading used
    energy_kwh: float | None = None  # delivered so far
    power_kw: float | None = None
    current_a: float | None = None
    current_a_per_phase: dict[str, float] | None = None
    voltage_v: float | None = None
    voltage_v_per_phase: dict[str, float] | None = None
    soc_pct: float | None = None


class SeriesPoint(BaseModel):
    t: datetime | None
    value: float
    unit: str | None = None
    phase: str | None = None


class TransactionMetrics(BaseModel):
    transaction: Transaction
    start_kwh: float | None = None
    current_kwh: float | None = None  # latest energy register (stop value once stopped)
    energy_kwh: float | None = None  # delivered so far
    max_power_kw: float | None = None
    latest: Readings
    readings: int  # number of meter values stored for this transaction
    series: dict[str, list[SeriesPoint]] | None = None


class Health(BaseModel):
    db: str
    replica_lag_s: int | None = None
    # Newest heartbeat / status / transaction the database has seen. If this is
    # old while chargers are in use, the database (replica) has stopped updating.
    data_as_of: datetime | None = None
