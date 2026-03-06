from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.certificate_hash_data_hash_algorithm import CertificateHashDataHashAlgorithm
from ..models.certificate_hash_data_hash_algorithm import check_certificate_hash_data_hash_algorithm
from typing import cast






T = TypeVar("T", bound="CertificateHashData")



@_attrs_define
class CertificateHashData:
    """ 
        Attributes:
            hash_algorithm (CertificateHashDataHashAlgorithm):
            issuer_key_hash (str):
            issuer_name_hash (str):
            serial_number (str):
     """

    hash_algorithm: CertificateHashDataHashAlgorithm
    issuer_key_hash: str
    issuer_name_hash: str
    serial_number: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        hash_algorithm: str = self.hash_algorithm

        issuer_key_hash = self.issuer_key_hash

        issuer_name_hash = self.issuer_name_hash

        serial_number = self.serial_number


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "hashAlgorithm": hash_algorithm,
            "issuerKeyHash": issuer_key_hash,
            "issuerNameHash": issuer_name_hash,
            "serialNumber": serial_number,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        hash_algorithm = check_certificate_hash_data_hash_algorithm(d.pop("hashAlgorithm"))




        issuer_key_hash = d.pop("issuerKeyHash")

        issuer_name_hash = d.pop("issuerNameHash")

        serial_number = d.pop("serialNumber")

        certificate_hash_data = cls(
            hash_algorithm=hash_algorithm,
            issuer_key_hash=issuer_key_hash,
            issuer_name_hash=issuer_name_hash,
            serial_number=serial_number,
        )


        certificate_hash_data.additional_properties = d
        return certificate_hash_data

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
