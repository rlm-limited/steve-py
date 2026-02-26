from typing import Literal, cast

GetLogParamsLogType = Literal["DiagnosticsLog", "SecurityLog"]

GET_LOG_PARAMS_LOG_TYPE_VALUES: set[GetLogParamsLogType] = {
    "DiagnosticsLog",
    "SecurityLog",
}


def check_get_log_params_log_type(value: str) -> GetLogParamsLogType:
    if value in GET_LOG_PARAMS_LOG_TYPE_VALUES:
        return cast(GetLogParamsLogType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_LOG_PARAMS_LOG_TYPE_VALUES!r}")
