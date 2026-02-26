from typing import Literal, cast

SuccessResponseDeleteCertificateStatusEnumTypeResponse = Literal["Accepted", "Failed", "NotFound"]

SUCCESS_RESPONSE_DELETE_CERTIFICATE_STATUS_ENUM_TYPE_RESPONSE_VALUES: set[
    SuccessResponseDeleteCertificateStatusEnumTypeResponse
] = {
    "Accepted",
    "Failed",
    "NotFound",
}


def check_success_response_delete_certificate_status_enum_type_response(
    value: str,
) -> SuccessResponseDeleteCertificateStatusEnumTypeResponse:
    if value in SUCCESS_RESPONSE_DELETE_CERTIFICATE_STATUS_ENUM_TYPE_RESPONSE_VALUES:
        return cast(SuccessResponseDeleteCertificateStatusEnumTypeResponse, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUCCESS_RESPONSE_DELETE_CERTIFICATE_STATUS_ENUM_TYPE_RESPONSE_VALUES!r}"
    )
