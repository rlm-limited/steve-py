from typing import Literal, cast

SuccessResponseTriggerMessageStatusEnumTypeResponse = Literal["Accepted", "NotImplemented", "Rejected"]

SUCCESS_RESPONSE_TRIGGER_MESSAGE_STATUS_ENUM_TYPE_RESPONSE_VALUES: set[
    SuccessResponseTriggerMessageStatusEnumTypeResponse
] = {
    "Accepted",
    "NotImplemented",
    "Rejected",
}


def check_success_response_trigger_message_status_enum_type_response(
    value: str,
) -> SuccessResponseTriggerMessageStatusEnumTypeResponse:
    if value in SUCCESS_RESPONSE_TRIGGER_MESSAGE_STATUS_ENUM_TYPE_RESPONSE_VALUES:
        return cast(SuccessResponseTriggerMessageStatusEnumTypeResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_TRIGGER_MESSAGE_STATUS_ENUM_TYPE_RESPONSE_VALUES!r}"
    )
