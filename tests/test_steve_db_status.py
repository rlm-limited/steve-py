from steve_db.chargers import pick_status


def rows(*statuses):
    return [{"status": s, "error_code": "NoError", "status_timestamp": None} for s in statuses]


def test_single_row_is_kept():
    assert pick_status(rows("Preparing"), in_transaction=False)["status"] == "Preparing"


def test_tie_during_a_transaction_prefers_charging():
    assert pick_status(rows("Preparing", "Charging"), in_transaction=True)["status"] == "Charging"
    assert pick_status(rows("Charging", "Preparing"), in_transaction=True)["status"] == "Charging"


def test_tie_without_a_transaction_prefers_available():
    assert pick_status(rows("Finishing", "Available"), in_transaction=False)["status"] == "Available"
    assert pick_status(rows("Charging", "Available"), in_transaction=False)["status"] == "Available"


def test_faulted_always_wins():
    assert pick_status(rows("Charging", "Faulted"), in_transaction=True)["status"] == "Faulted"
    assert pick_status(rows("Available", "Faulted"), in_transaction=False)["status"] == "Faulted"
