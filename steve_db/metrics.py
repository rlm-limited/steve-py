"""
Turn raw OCPP meter values into transaction metrics.

Pure functions only: input is the rows of `connector_meter_value` for one
transaction (dicts with value_timestamp, value, measurand, unit, phase), so this
module works the same whatever the data source is.

OCPP 1.6 conventions handled here:
  - a missing measurand means Energy.Active.Import.Register;
  - a missing unit means Wh for energy and W for power;
  - three-phase chargers may report per phase (L1, L2, L3, L1-N, ...) instead of,
    or as well as, a total with no phase.
"""

from collections import defaultdict
from datetime import datetime
from typing import Any, Iterable

ENERGY = "Energy.Active.Import.Register"
POWER = "Power.Active.Import"
CURRENT = "Current.Import"
VOLTAGE = "Voltage"
SOC = "SoC"

Row = dict[str, Any]


def parse_number(value: Any) -> float | None:
    """A meter value as float, or None if it is empty or not numeric (e.g. SignedData)."""
    if value is None:
        return None
    try:
        return float(str(value).strip())
    except ValueError:
        return None


def to_kwh(value: float, unit: str | None) -> float:
    return value if (unit or "").lower() == "kwh" else value / 1000


def to_kw(value: float, unit: str | None) -> float:
    return value if (unit or "").lower() == "kw" else value / 1000


def normalise(rows: Iterable[Row]) -> list[Row]:
    """
    Numeric readings with a measurand filled in; energy in kWh, power in kW.

    Each result: {t, measurand, value, unit, phase}.
    """
    out: list[Row] = []
    for row in rows:
        value = parse_number(row.get("value"))
        if value is None:
            continue
        measurand = row.get("measurand") or ENERGY
        unit = row.get("unit")
        if measurand.startswith("Energy."):
            value, unit = to_kwh(value, unit), "kWh"
        elif measurand.startswith("Power."):
            value, unit = to_kw(value, unit), "kW"
        out.append(
            {
                "t": row.get("value_timestamp"),
                "measurand": measurand,
                "value": value,
                "unit": unit,
                "phase": row.get("phase") or None,
            }
        )
    return out


def _sort_key(reading: Row) -> datetime:
    return reading["t"] or datetime.min


def _is_line_phase(phase: str | None) -> bool:
    # L1, L2, L3, L1-N, L2-N, L3-N — not N, and not line-to-line voltages (L1-L2).
    return bool(phase) and phase.startswith("L") and (len(phase) == 2 or phase.endswith("-N"))


def _snapshot(readings: list[Row]) -> tuple[float | None, dict[str, float] | None, datetime | None]:
    """
    The latest reading of one measurand: (total, per_phase, timestamp).

    Total is the no-phase value if the charger sent one. Per phase is only filled
    when the charger reported phases.
    """
    if not readings:
        return None, None, None
    latest_t = max(_sort_key(r) for r in readings)
    at_latest = [r for r in readings if _sort_key(r) == latest_t]
    total = next((r["value"] for r in at_latest if r["phase"] is None), None)
    phases = {r["phase"]: r["value"] for r in at_latest if r["phase"] is not None}
    return total, (phases or None), at_latest[0]["t"]


def _power_totals(readings: list[Row]) -> list[float]:
    """Total power per timestamp: the no-phase value, else the sum of line phases."""
    by_time: dict[Any, list[Row]] = defaultdict(list)
    for r in readings:
        by_time[r["t"]].append(r)
    totals = []
    for group in by_time.values():
        total = next((r["value"] for r in group if r["phase"] is None), None)
        if total is None:
            line = [r["value"] for r in group if _is_line_phase(r["phase"])]
            total = sum(line) if line else None
        if total is not None:
            totals.append(total)
    return totals


def summarise(
    rows: Iterable[Row],
    start_wh: float | None,
    stop_wh: float | None,
    stopped: bool,
    include_series: bool = False,
) -> dict[str, Any]:
    """
    Metrics for one transaction.

    `start_wh` / `stop_wh` are the meter values from StartTransaction /
    StopTransaction (always Wh in OCPP 1.6).
    """
    readings = normalise(rows)
    by_measurand: dict[str, list[Row]] = defaultdict(list)
    for r in readings:
        by_measurand[r["measurand"]].append(r)

    start_kwh = start_wh / 1000 if start_wh is not None else None

    energy_rows = [r for r in by_measurand.get(ENERGY, []) if r["phase"] is None] or by_measurand.get(ENERGY, [])
    latest_energy, _, _ = _snapshot(energy_rows)
    if stopped and stop_wh is not None:
        current_kwh = stop_wh / 1000
    else:
        current_kwh = latest_energy if latest_energy is not None else start_kwh

    energy_kwh = None
    if start_kwh is not None and current_kwh is not None:
        energy_kwh = round(max(current_kwh - start_kwh, 0.0), 3)

    power_rows = by_measurand.get(POWER, [])
    power_total, power_phases, power_at = _snapshot(power_rows)
    if power_total is None and power_phases:
        line = [v for p, v in power_phases.items() if _is_line_phase(p)]
        power_total = sum(line) if line else None
    power_totals = _power_totals(power_rows)

    current_total, current_phases, current_at = _snapshot(by_measurand.get(CURRENT, []))
    voltage_total, voltage_phases, voltage_at = _snapshot(by_measurand.get(VOLTAGE, []))
    soc, _, soc_at = _snapshot(by_measurand.get(SOC, []))

    stamps = [t for t in (power_at, current_at, voltage_at, soc_at) if t is not None]
    if not stamps and readings:
        stamps = [max(_sort_key(r) for r in readings)]

    result: dict[str, Any] = {
        "start_kwh": _round(start_kwh),
        "current_kwh": _round(current_kwh),
        "energy_kwh": energy_kwh,
        "max_power_kw": _round(max(power_totals)) if power_totals else None,
        "latest": {
            "at": max(stamps) if stamps else None,
            "power_kw": _round(power_total),
            "current_a": _round(current_total),
            "current_a_per_phase": current_phases,
            "voltage_v": _round(voltage_total),
            "voltage_v_per_phase": voltage_phases,
            "soc_pct": _round(soc),
        },
        "readings": len(readings),
        "series": None,
    }
    if include_series:
        result["series"] = {
            m: [
                {"t": r["t"], "value": r["value"], "unit": r["unit"], "phase": r["phase"]}
                for r in sorted(rs, key=_sort_key)
            ]
            for m, rs in by_measurand.items()
        }
    return result


def _round(value: float | None, digits: int = 3) -> float | None:
    return round(value, digits) if value is not None else None
