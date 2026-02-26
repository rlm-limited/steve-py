from typing import Literal, cast

CertificateHashDataHashAlgorithm = Literal["SHA256", "SHA384", "SHA512"]

CERTIFICATE_HASH_DATA_HASH_ALGORITHM_VALUES: set[CertificateHashDataHashAlgorithm] = {
    "SHA256",
    "SHA384",
    "SHA512",
}


def check_certificate_hash_data_hash_algorithm(value: str) -> CertificateHashDataHashAlgorithm:
    if value in CERTIFICATE_HASH_DATA_HASH_ALGORITHM_VALUES:
        return cast(CertificateHashDataHashAlgorithm, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CERTIFICATE_HASH_DATA_HASH_ALGORITHM_VALUES!r}")
