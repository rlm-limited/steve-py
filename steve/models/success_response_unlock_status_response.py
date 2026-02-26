from typing import Literal, cast

SuccessResponseUnlockStatusResponse = Literal["NotSupported", "Unlocked", "UnlockFailed"]

SUCCESS_RESPONSE_UNLOCK_STATUS_RESPONSE_VALUES: set[SuccessResponseUnlockStatusResponse] = {
    "NotSupported",
    "Unlocked",
    "UnlockFailed",
}


def check_success_response_unlock_status_response(value: str) -> SuccessResponseUnlockStatusResponse:
    if value in SUCCESS_RESPONSE_UNLOCK_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseUnlockStatusResponse, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_UNLOCK_STATUS_RESPONSE_VALUES!r}")
