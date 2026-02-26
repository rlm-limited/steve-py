from typing import Literal, cast

SuccessResponseTriggerMessageStatusResponse = Literal["Accepted", "NotImplemented", "Rejected"]

SUCCESS_RESPONSE_TRIGGER_MESSAGE_STATUS_RESPONSE_VALUES: set[SuccessResponseTriggerMessageStatusResponse] = {
    "Accepted",
    "NotImplemented",
    "Rejected",
}


def check_success_response_trigger_message_status_response(value: str) -> SuccessResponseTriggerMessageStatusResponse:
    if value in SUCCESS_RESPONSE_TRIGGER_MESSAGE_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseTriggerMessageStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_TRIGGER_MESSAGE_STATUS_RESPONSE_VALUES!r}"
    )
