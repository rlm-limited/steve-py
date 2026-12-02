"""
Integration tests against a real SteVe database. Skipped unless STEVE_TEST_DB_URL
points at one (a read-only user is enough), e.g. the local stack in
EVStationAPI/server/local with its simulator running:

    STEVE_TEST_DB_URL=mysql+pymysql://ev_ro:ev_ro@127.0.0.1:3307/stevedb uv run pytest tests/test_steve_db_live.py
"""

import os

import pytest

from steve_db import SteveDB, TransactionQuery, TransactionStatus

URL = os.getenv("STEVE_TEST_DB_URL")
pytestmark = pytest.mark.skipif(not URL, reason="STEVE_TEST_DB_URL is not set")


@pytest.fixture(scope="module")
def db():
    return SteveDB(URL)


def test_health(db):
    assert db.health().db == "ok"


def test_empty_refids_return_nothing(db):
    assert db.chargers([]) == []
    assert db.transactions([]).total == 0


def test_chargers_are_limited_to_the_refids_given(db):
    every = db.chargers()
    if not every:
        pytest.skip("no chargers in this database")
    one = every[0].id
    assert [c.id for c in db.chargers([one])] == [one]
    assert db.charger("no-such-charger") is None


def test_transactions_filter_by_charger_and_status(db):
    every = db.chargers()
    if not every:
        pytest.skip("no chargers in this database")
    refids = [c.id for c in every[:2]]
    page = db.transactions(refids, TransactionQuery(status=TransactionStatus.active, limit=10))
    assert all(t.charger_id in refids for t in page.items)
    assert all(t.status is TransactionStatus.active and t.stopped_at is None for t in page.items)


def test_latest_readings_for_active_transactions(db):
    active = db.transactions(None, TransactionQuery(status=TransactionStatus.active, limit=20)).items
    if not active:
        pytest.skip("no active transactions")
    readings = db.latest_readings([t.id for t in active] + [999_999_999])
    assert set(readings) == {t.id for t in active}  # unknown ids are left out
    metrics = db.transaction_metrics(active[0].id, include_series=True)
    assert metrics.readings >= 0 and metrics.series is not None


def test_connection_cannot_write(db):
    with pytest.raises(Exception):
        db.db.fetch_all("DELETE FROM charge_box WHERE 1 = 0")


def test_pages_do_not_overlap_and_cover_everything(db):
    first = db.transactions(None, TransactionQuery(limit=2))
    if first.total < 3:
        pytest.skip("need at least 3 transactions")
    pin = first.newest_id
    seen = []
    for page in range((first.total + 1) // 2):
        p = db.transactions(None, TransactionQuery(limit=2, offset=page * 2, max_id=pin))
        seen += [t.id for t in p.items]
    assert len(seen) == len(set(seen)) == first.total
    assert seen == sorted(seen, reverse=True)
    assert seen[0] == pin


def test_max_id_pins_pages_and_counts_newer(db):
    first = db.transactions(None, TransactionQuery(limit=5))
    if first.total < 3:
        pytest.skip("need at least 3 transactions")
    ids = [t.id for t in first.items]
    pinned = db.transactions(None, TransactionQuery(limit=5, max_id=ids[2]))
    assert pinned.items[0].id == ids[2]  # as if the two newest had not arrived yet
    assert pinned.newer == 2
    assert pinned.total == first.total - 2
    assert pinned.newest_id == first.newest_id
