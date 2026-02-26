from typing import Literal, cast

SuccessResponseUpdateFirmwareStatusEnumTypeResponse = Literal[
    "Accepted", "AcceptedCanceled", "InvalidCertificate", "Rejected", "RevokedCertificate"
]

SUCCESS_RESPONSE_UPDATE_FIRMWARE_STATUS_ENUM_TYPE_RESPONSE_VALUES: set[
    SuccessResponseUpdateFirmwareStatusEnumTypeResponse
] = {
    "Accepted",
    "AcceptedCanceled",
    "InvalidCertificate",
    "Rejected",
    "RevokedCertificate",
}


def check_success_response_update_firmware_status_enum_type_response(
    value: str,
) -> SuccessResponseUpdateFirmwareStatusEnumTypeResponse:
    if value in SUCCESS_RESPONSE_UPDATE_FIRMWARE_STATUS_ENUM_TYPE_RESPONSE_VALUES:
        return cast(SuccessResponseUpdateFirmwareStatusEnumTypeResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_UPDATE_FIRMWARE_STATUS_ENUM_TYPE_RESPONSE_VALUES!r}"
    )
