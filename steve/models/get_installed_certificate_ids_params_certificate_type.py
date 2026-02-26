from typing import Literal, cast

GetInstalledCertificateIdsParamsCertificateType = Literal["CentralSystemRootCertificate", "ManufacturerRootCertificate"]

GET_INSTALLED_CERTIFICATE_IDS_PARAMS_CERTIFICATE_TYPE_VALUES: set[GetInstalledCertificateIdsParamsCertificateType] = {
    "CentralSystemRootCertificate",
    "ManufacturerRootCertificate",
}


def check_get_installed_certificate_ids_params_certificate_type(
    value: str,
) -> GetInstalledCertificateIdsParamsCertificateType:
    if value in GET_INSTALLED_CERTIFICATE_IDS_PARAMS_CERTIFICATE_TYPE_VALUES:
        return cast(GetInstalledCertificateIdsParamsCertificateType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {GET_INSTALLED_CERTIFICATE_IDS_PARAMS_CERTIFICATE_TYPE_VALUES!r}"
    )
