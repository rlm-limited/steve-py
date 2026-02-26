from typing import Literal, cast

GetLogResponseStatus = Literal["Accepted", "AcceptedCanceled", "Rejected"]

GET_LOG_RESPONSE_STATUS_VALUES: set[GetLogResponseStatus] = {
    "Accepted",
    "AcceptedCanceled",
    "Rejected",
}


def check_get_log_response_status(value: str) -> GetLogResponseStatus:
    if value in GET_LOG_RESPONSE_STATUS_VALUES:
        return cast(GetLogResponseStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_LOG_RESPONSE_STATUS_VALUES!r}")
