from typing import Literal, cast

SuccessResponseClearChargingProfileStatusResponse = Literal["Accepted", "Unknown"]

SUCCESS_RESPONSE_CLEAR_CHARGING_PROFILE_STATUS_RESPONSE_VALUES: set[
    SuccessResponseClearChargingProfileStatusResponse
] = {
    "Accepted",
    "Unknown",
}


def check_success_response_clear_charging_profile_status_response(
    value: str,
) -> SuccessResponseClearChargingProfileStatusResponse:
    if value in SUCCESS_RESPONSE_CLEAR_CHARGING_PROFILE_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseClearChargingProfileStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_CLEAR_CHARGING_PROFILE_STATUS_RESPONSE_VALUES!r}"
    )
