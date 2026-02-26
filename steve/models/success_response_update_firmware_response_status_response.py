from typing import Literal, cast

SuccessResponseUpdateFirmwareResponseStatusResponse = Literal["OK"]

SUCCESS_RESPONSE_UPDATE_FIRMWARE_RESPONSE_STATUS_RESPONSE_VALUES: set[
    SuccessResponseUpdateFirmwareResponseStatusResponse
] = {
    "OK",
}


def check_success_response_update_firmware_response_status_response(
    value: str,
) -> SuccessResponseUpdateFirmwareResponseStatusResponse:
    if value in SUCCESS_RESPONSE_UPDATE_FIRMWARE_RESPONSE_STATUS_RESPONSE_VALUES:
        return cast(SuccessResponseUpdateFirmwareResponseStatusResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_UPDATE_FIRMWARE_RESPONSE_STATUS_RESPONSE_VALUES!r}"
    )
