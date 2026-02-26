from typing import Literal, cast

SuccessResponseChargingProfileStatusResponse = Literal["Accepted", "NotSupported", "Rejected"]

SUCCESS_RESPONSE_CHARGING_PROFILE_STATUS_RESPONSE_VALUES: set[SuccessResponseChargingProfileStatusResponse] = {
    "Accepted",
    "NotSupported",
    "Rejected",
}


def check_success_response_charging_profile_status_response(value: str) -> SuccessResponseChargingProfileStatusResponse:
    if value in SUCCESS_RESPONSE_CHARGING_PROFILE_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseChargingProfileStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_CHARGING_PROFILE_STATUS_RESPONSE_VALUES!r}"
    )
