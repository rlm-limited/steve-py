from datetime import datetime, timezone

from steve_db import metrics


def t(minute: int) -> datetime:
    return datetime(2026, 11, 20, 10, minute, tzinfo=timezone.utc)


def reading(minute, value, measurand=None, unit=None, phase=None):
    return {"value_timestamp": t(minute), "value": value, "measurand": measurand, "unit": unit, "phase": phase}


def test_missing_measurand_and_unit_mean_energy_in_wh():
    out = metrics.normalise([reading(0, "1500")])
    assert out[0]["measurand"] == metrics.ENERGY
    assert out[0]["value"] == 1.5
    assert out[0]["unit"] == "kWh"


def test_kwh_and_kw_units_are_kept():
    out = metrics.normalise(
        [reading(0, "2.5", metrics.ENERGY, "kWh"), reading(0, "7", metrics.POWER, "kW")]
    )
    assert [r["value"] for r in out] == [2.5, 7.0]


def test_non_numeric_values_are_skipped():
    assert metrics.normalise([reading(0, "<signed data>"), reading(1, None), reading(2, "")]) == []


def test_active_transaction_uses_latest_register():
    rows = [
        reading(0, "10000"),
        reading(5, "12500"),
        reading(5, "7400", metrics.POWER, "W"),
        reading(5, "32", metrics.CURRENT, "A"),
        reading(5, "230", metrics.VOLTAGE, "V"),
        reading(5, "64", metrics.SOC, "Percent"),
    ]
    s = metrics.summarise(rows, start_wh=10000, stop_wh=None, stopped=False)
    assert s["start_kwh"] == 10.0
    assert s["current_kwh"] == 12.5
    assert s["energy_kwh"] == 2.5
    assert s["latest"]["power_kw"] == 7.4
    assert s["latest"]["current_a"] == 32
    assert s["latest"]["voltage_v"] == 230
    assert s["latest"]["soc_pct"] == 64
    assert s["latest"]["at"] == t(5)
    assert s["readings"] == 6
    assert s["series"] is None


def test_stopped_transaction_uses_stop_value():
    rows = [reading(0, "10000"), reading(5, "12000")]
    s = metrics.summarise(rows, start_wh=10000, stop_wh=13000, stopped=True)
    assert s["current_kwh"] == 13.0
    assert s["energy_kwh"] == 3.0


def test_no_meter_values_falls_back_to_start():
    s = metrics.summarise([], start_wh=5000, stop_wh=None, stopped=False)
    assert s["current_kwh"] == 5.0
    assert s["energy_kwh"] == 0.0
    assert s["latest"]["power_kw"] is None
    assert s["readings"] == 0


def test_three_phase_power_is_summed_and_current_reported_per_phase():
    rows = [
        reading(1, "2000", metrics.POWER, "W", "L1"),
        reading(1, "2100", metrics.POWER, "W", "L2"),
        reading(1, "1900", metrics.POWER, "W", "L3"),
        reading(2, "3000", metrics.POWER, "W", "L1"),
        reading(2, "3000", metrics.POWER, "W", "L2"),
        reading(2, "3000", metrics.POWER, "W", "L3"),
        reading(2, "13", metrics.CURRENT, "A", "L1"),
        reading(2, "12", metrics.CURRENT, "A", "L2"),
    ]
    s = metrics.summarise(rows, start_wh=0, stop_wh=None, stopped=False)
    assert s["latest"]["power_kw"] == 9.0
    assert s["max_power_kw"] == 9.0
    assert s["latest"]["current_a"] is None
    assert s["latest"]["current_a_per_phase"] == {"L1": 13, "L2": 12}


def test_total_power_preferred_over_phases():
    rows = [
        reading(1, "7000", metrics.POWER, "W"),
        reading(1, "2000", metrics.POWER, "W", "L1"),
    ]
    s = metrics.summarise(rows, start_wh=0, stop_wh=None, stopped=False)
    assert s["latest"]["power_kw"] == 7.0
    assert s["max_power_kw"] == 7.0


def test_series_grouped_by_measurand_in_time_order():
    rows = [reading(5, "2000"), reading(1, "1000"), reading(1, "3500", metrics.POWER, "W")]
    s = metrics.summarise(rows, start_wh=0, stop_wh=None, stopped=False, include_series=True)
    assert [p["value"] for p in s["series"][metrics.ENERGY]] == [1.0, 2.0]
    assert s["series"][metrics.POWER][0]["value"] == 3.5


def test_overall_status_priority():
    from steve_db.chargers import overall_status
    from steve_db.models import Connector

    def status(*states, with_zero=None):
        cs = [Connector(connector_id=i + 1, status=s) for i, s in enumerate(states)]
        if with_zero:
            cs.insert(0, Connector(connector_id=0, status=with_zero))
        return overall_status(cs)

    assert status("Available", "Charging") == "Charging"
    assert status("Charging", "Faulted") == "Faulted"
    assert status("Available", "SuspendedEV") == "SuspendedEV"
    assert status("Available", "Available", with_zero="Faulted") == "Available"  # connector 0 ignored
    assert status() is None
