from typing import Literal, cast

SuccessResponseCancelReservationStatusResponse = Literal["Accepted", "Rejected"]

SUCCESS_RESPONSE_CANCEL_RESERVATION_STATUS_RESPONSE_VALUES: set[SuccessResponseCancelReservationStatusResponse] = {
    "Accepted",
    "Rejected",
}


def check_success_response_cancel_reservation_status_response(
    value: str,
) -> SuccessResponseCancelReservationStatusResponse:
    if value in SUCCESS_RESPONSE_CANCEL_RESERVATION_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseCancelReservationStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_CANCEL_RESERVATION_STATUS_RESPONSE_VALUES!r}"
    )
