from typing import Literal, cast

SuccessResponseInstallCertificateStatusEnumTypeResponse = Literal["Accepted", "Failed", "Rejected"]

SUCCESS_RESPONSE_INSTALL_CERTIFICATE_STATUS_ENUM_TYPE_RESPONSE_VALUES: set[
    SuccessResponseInstallCertificateStatusEnumTypeResponse
] = {
    "Accepted",
    "Failed",
    "Rejected",
}


def check_success_response_install_certificate_status_enum_type_response(
    value: str,
) -> SuccessResponseInstallCertificateStatusEnumTypeResponse:
    if value in SUCCESS_RESPONSE_INSTALL_CERTIFICATE_STATUS_ENUM_TYPE_RESPONSE_VALUES:
        return cast(SuccessResponseInstallCertificateStatusEnumTypeResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_INSTALL_CERTIFICATE_STATUS_ENUM_TYPE_RESPONSE_VALUES!r}"
    )
