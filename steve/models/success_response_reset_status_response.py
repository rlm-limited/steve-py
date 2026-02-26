from typing import Literal, cast

SuccessResponseResetStatusResponse = Literal["Accepted", "Rejected"]

SUCCESS_RESPONSE_RESET_STATUS_RESPONSE_VALUES: set[SuccessResponseResetStatusResponse] = {
    "Accepted",
    "Rejected",
}


def check_success_response_reset_status_response(value: str) -> SuccessResponseResetStatusResponse:
    if value in SUCCESS_RESPONSE_RESET_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseResetStatusResponse, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_RESET_STATUS_RESPONSE_VALUES!r}")
