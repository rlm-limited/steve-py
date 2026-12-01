"""
Commands to chargers, sent through SteVe's REST API.

Each call returns as soon as SteVe answers with the charger's response (or an
error); it never sleeps or polls. Confirming the effect (e.g. that a stopped
transaction now has a stop recorded) is the caller's job, through steve_db.
"""

from dataclasses import dataclass, field
from typing import Any

from steve import Client
from steve.api.ocpp_operations_controller import remote_stop_transaction
from steve.models.api_error_response import ApiErrorResponse
from steve.models.ocpp_operation_response_remote_start_stop_status import (
    OcppOperationResponseRemoteStartStopStatus,
)
from steve.models.remote_stop_transaction_params import RemoteStopTransactionParams
from steve.types import Unset


@dataclass
class CommandResult:
    accepted: bool  # the charger answered Accepted
    status: str  # Accepted | Rejected | Error
    detail: str | None = None  # why, when not accepted
    response: dict[str, Any] = field(default_factory=dict)  # SteVe's raw response, for the audit log


class Commands:
    def __init__(self, client: Client) -> None:
        self.client = client

    def remote_stop(self, charge_box_id: str, transaction_id: int) -> CommandResult:
        """Ask the charger to stop an OCPP transaction (any transaction: app, RFID or local)."""
        body = RemoteStopTransactionParams(charge_box_id_list=[charge_box_id], transaction_id=int(transaction_id))
        try:
            response = remote_stop_transaction.sync_detailed(client=self.client, body=body)
        except Exception as exc:  # network, timeout, bad JSON
            return CommandResult(accepted=False, status="Error", detail=f"{type(exc).__name__}: {exc}")

        raw = _json(response.content)
        parsed = response.parsed
        if isinstance(parsed, ApiErrorResponse):
            return CommandResult(accepted=False, status="Error", detail=_unset(parsed.message), response=raw)
        if not isinstance(parsed, OcppOperationResponseRemoteStartStopStatus):
            return CommandResult(
                accepted=False, status="Error", detail=f"HTTP {int(response.status_code)} from SteVe", response=raw
            )
        return _from_operation(parsed, charge_box_id, raw)


def _from_operation(
    op: OcppOperationResponseRemoteStartStopStatus, charge_box_id: str, raw: dict[str, Any]
) -> CommandResult:
    for success in _list(op.success_responses):
        if _unset(success.charge_box_id) in (None, charge_box_id):
            status = _unset(success.response) or "Rejected"
            return CommandResult(
                accepted=status == "Accepted",
                status=status,
                detail=None if status == "Accepted" else "The charger rejected the request",
                response=raw,
            )
    for error in _list(op.error_responses):
        detail = " - ".join(str(x) for x in (_unset(error.error_code), _unset(error.error_description)) if x)
        return CommandResult(accepted=False, status="Error", detail=detail or "The charger returned an error", response=raw)
    for exc in _list(op.exceptions):
        return CommandResult(
            accepted=False, status="Error", detail=_unset(exc.exception_message) or "SteVe could not reach the charger",
            response=raw,
        )
    return CommandResult(accepted=False, status="Error", detail="No response from the charger", response=raw)


def _unset(value):
    return None if isinstance(value, Unset) else value


def _list(value) -> list:
    return [] if isinstance(value, Unset) or value is None else list(value)


def _json(content: bytes) -> dict[str, Any]:
    import json

    try:
        data = json.loads(content or b"{}")
        return data if isinstance(data, dict) else {"body": data}
    except ValueError:
        return {"body": content.decode(errors="replace")[:2000]}
