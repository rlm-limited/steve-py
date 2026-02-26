from typing import Literal, cast

SuccessResponseRemoteStartStopStatusResponse = Literal["Accepted", "Rejected"]

SUCCESS_RESPONSE_REMOTE_START_STOP_STATUS_RESPONSE_VALUES: set[SuccessResponseRemoteStartStopStatusResponse] = {
    "Accepted",
    "Rejected",
}


def check_success_response_remote_start_stop_status_response(
    value: str,
) -> SuccessResponseRemoteStartStopStatusResponse:
    if value in SUCCESS_RESPONSE_REMOTE_START_STOP_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseRemoteStartStopStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_REMOTE_START_STOP_STATUS_RESPONSE_VALUES!r}"
    )
