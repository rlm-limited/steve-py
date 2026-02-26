from typing import Literal, cast

SuccessResponseClearCacheStatusResponse = Literal["Accepted", "Rejected"]

SUCCESS_RESPONSE_CLEAR_CACHE_STATUS_RESPONSE_VALUES: set[SuccessResponseClearCacheStatusResponse] = {
    "Accepted",
    "Rejected",
}


def check_success_response_clear_cache_status_response(value: str) -> SuccessResponseClearCacheStatusResponse:
    if value in SUCCESS_RESPONSE_CLEAR_CACHE_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseClearCacheStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_CLEAR_CACHE_STATUS_RESPONSE_VALUES!r}"
    )
