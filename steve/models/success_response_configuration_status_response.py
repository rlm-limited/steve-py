from typing import Literal, cast

SuccessResponseConfigurationStatusResponse = Literal["Accepted", "NotSupported", "RebootRequired", "Rejected"]

SUCCESS_RESPONSE_CONFIGURATION_STATUS_RESPONSE_VALUES: set[SuccessResponseConfigurationStatusResponse] = {
    "Accepted",
    "NotSupported",
    "RebootRequired",
    "Rejected",
}


def check_success_response_configuration_status_response(value: str) -> SuccessResponseConfigurationStatusResponse:
    if value in SUCCESS_RESPONSE_CONFIGURATION_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseConfigurationStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_CONFIGURATION_STATUS_RESPONSE_VALUES!r}"
    )
