from typing import Literal, cast

SuccessResponseUpdateStatusResponse = Literal["Accepted", "Failed", "NotSupported", "VersionMismatch"]

SUCCESS_RESPONSE_UPDATE_STATUS_RESPONSE_VALUES: set[SuccessResponseUpdateStatusResponse] = {
    "Accepted",
    "Failed",
    "NotSupported",
    "VersionMismatch",
}


def check_success_response_update_status_response(value: str) -> SuccessResponseUpdateStatusResponse:
    if value in SUCCESS_RESPONSE_UPDATE_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseUpdateStatusResponse, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_UPDATE_STATUS_RESPONSE_VALUES!r}")
