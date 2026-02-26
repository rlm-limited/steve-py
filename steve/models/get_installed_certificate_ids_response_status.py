from typing import Literal, cast

GetInstalledCertificateIdsResponseStatus = Literal["Accepted", "NotFound"]

GET_INSTALLED_CERTIFICATE_IDS_RESPONSE_STATUS_VALUES: set[GetInstalledCertificateIdsResponseStatus] = {
    "Accepted",
    "NotFound",
}


def check_get_installed_certificate_ids_response_status(value: str) -> GetInstalledCertificateIdsResponseStatus:
    if value in GET_INSTALLED_CERTIFICATE_IDS_RESPONSE_STATUS_VALUES:
        return cast(GetInstalledCertificateIdsResponseStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_INSTALLED_CERTIFICATE_IDS_RESPONSE_STATUS_VALUES!r}"
    )
