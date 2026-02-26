from typing import Literal, cast

InstallCertificateParamsCertificateType = Literal["CentralSystemRootCertificate", "ManufacturerRootCertificate"]

INSTALL_CERTIFICATE_PARAMS_CERTIFICATE_TYPE_VALUES: set[InstallCertificateParamsCertificateType] = {
    "CentralSystemRootCertificate",
    "ManufacturerRootCertificate",
}


def check_install_certificate_params_certificate_type(value: str) -> InstallCertificateParamsCertificateType:
    if value in INSTALL_CERTIFICATE_PARAMS_CERTIFICATE_TYPE_VALUES:
        return cast(InstallCertificateParamsCertificateType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INSTALL_CERTIFICATE_PARAMS_CERTIFICATE_TYPE_VALUES!r}"
    )
