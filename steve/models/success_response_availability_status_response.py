from typing import Literal, cast

SuccessResponseAvailabilityStatusResponse = Literal["Accepted", "Rejected", "Scheduled"]

SUCCESS_RESPONSE_AVAILABILITY_STATUS_RESPONSE_VALUES: set[SuccessResponseAvailabilityStatusResponse] = {
    "Accepted",
    "Rejected",
    "Scheduled",
}


def check_success_response_availability_status_response(value: str) -> SuccessResponseAvailabilityStatusResponse:
    if value in SUCCESS_RESPONSE_AVAILABILITY_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseAvailabilityStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_AVAILABILITY_STATUS_RESPONSE_VALUES!r}"
    )
