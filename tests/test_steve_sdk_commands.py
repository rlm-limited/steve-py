import json

import httpx
import pytest

from steve_sdk import DatabaseNotConfigured, SteveSDK


def sdk_answering(status_code: int, body: dict) -> tuple[SteveSDK, list[httpx.Request]]:
    seen: list[httpx.Request] = []

    def handler(request: httpx.Request) -> httpx.Response:
        seen.append(request)
        return httpx.Response(status_code, json=body)

    sdk = SteveSDK("http://steve.test", username="admin", password="key")
    sdk.rest.set_httpx_client(httpx.Client(base_url="http://steve.test", transport=httpx.MockTransport(handler)))
    return sdk, seen


def test_remote_stop_accepted_sends_the_transaction_and_charger():
    sdk, seen = sdk_answering(
        200, {"taskId": 1, "taskFinished": True, "successResponses": [{"chargeBoxId": "CP-1", "response": "Accepted"}]}
    )
    result = sdk.commands.remote_stop("CP-1", 42)
    assert result.accepted and result.status == "Accepted"
    assert result.response["taskId"] == 1
    body = json.loads(seen[0].content)
    assert seen[0].url.path == "/api/v1/operations/RemoteStopTransaction"
    assert body["chargeBoxIdList"] == ["CP-1"] and body["transactionId"] == 42


def test_remote_stop_rejected_by_charger():
    sdk, _ = sdk_answering(200, {"successResponses": [{"chargeBoxId": "CP-1", "response": "Rejected"}]})
    result = sdk.commands.remote_stop("CP-1", 42)
    assert not result.accepted and result.status == "Rejected"


def test_remote_stop_charger_error():
    sdk, _ = sdk_answering(
        200, {"errorResponses": [{"chargeBoxId": "CP-1", "errorCode": "InternalError", "errorDescription": "boom"}]}
    )
    result = sdk.commands.remote_stop("CP-1", 42)
    assert result.status == "Error" and "InternalError" in result.detail


def test_remote_stop_charger_offline():
    sdk, _ = sdk_answering(200, {"exceptions": [{"chargeBoxId": "CP-1", "exceptionMessage": "not connected"}]})
    result = sdk.commands.remote_stop("CP-1", 42)
    assert result.status == "Error" and result.detail == "not connected"


def test_remote_stop_steve_rejects_request():
    sdk, _ = sdk_answering(400, {"status": 400, "message": "Unknown chargeBoxId"})
    result = sdk.commands.remote_stop("CP-X", 42)
    assert result.status == "Error" and result.detail == "Unknown chargeBoxId"


def test_remote_stop_network_failure_is_reported_not_raised():
    def handler(request):
        raise httpx.ConnectError("refused")

    sdk = SteveSDK("http://steve.test")
    sdk.rest.set_httpx_client(httpx.Client(base_url="http://steve.test", transport=httpx.MockTransport(handler)))
    result = sdk.commands.remote_stop("CP-1", 1)
    assert result.status == "Error" and "ConnectError" in result.detail


def test_reads_need_a_database():
    sdk = SteveSDK("http://steve.test")
    assert not sdk.has_db
    with pytest.raises(DatabaseNotConfigured):
        sdk.db.chargers()
