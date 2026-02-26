from typing import Literal, cast

SuccessResponseReservationStatusResponse = Literal["Accepted", "Faulted", "Occupied", "Rejected", "Unavailable"]

SUCCESS_RESPONSE_RESERVATION_STATUS_RESPONSE_VALUES: set[SuccessResponseReservationStatusResponse] = {
    "Accepted",
    "Faulted",
    "Occupied",
    "Rejected",
    "Unavailable",
}


def check_success_response_reservation_status_response(value: str) -> SuccessResponseReservationStatusResponse:
    if value in SUCCESS_RESPONSE_RESERVATION_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseReservationStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_RESERVATION_STATUS_RESPONSE_VALUES!r}"
    )
