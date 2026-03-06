from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.get_installed_certificate_ids_response_status import check_get_installed_certificate_ids_response_status
from ..models.get_installed_certificate_ids_response_status import GetInstalledCertificateIdsResponseStatus
from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.certificate_hash_data import CertificateHashData





T = TypeVar("T", bound="GetInstalledCertificateIdsResponse")



@_attrs_define
class GetInstalledCertificateIdsResponse:
    """ 
        Attributes:
            status (GetInstalledCertificateIdsResponseStatus):
            certificate_hash_data (list[CertificateHashData] | Unset):
     """

    status: GetInstalledCertificateIdsResponseStatus
    certificate_hash_data: list[CertificateHashData] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.certificate_hash_data import CertificateHashData
        status: str = self.status

        certificate_hash_data: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.certificate_hash_data, Unset):
            certificate_hash_data = []
            for certificate_hash_data_item_data in self.certificate_hash_data:
                certificate_hash_data_item = certificate_hash_data_item_data.to_dict()
                certificate_hash_data.append(certificate_hash_data_item)




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "status": status,
        })
        if certificate_hash_data is not UNSET:
            field_dict["certificateHashData"] = certificate_hash_data

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.certificate_hash_data import CertificateHashData
        d = dict(src_dict)
        status = check_get_installed_certificate_ids_response_status(d.pop("status"))




        _certificate_hash_data = d.pop("certificateHashData", UNSET)
        certificate_hash_data: list[CertificateHashData] | Unset = UNSET
        if _certificate_hash_data is not UNSET:
            certificate_hash_data = []
            for certificate_hash_data_item_data in _certificate_hash_data:
                certificate_hash_data_item = CertificateHashData.from_dict(certificate_hash_data_item_data)



                certificate_hash_data.append(certificate_hash_data_item)


        get_installed_certificate_ids_response = cls(
            status=status,
            certificate_hash_data=certificate_hash_data,
        )


        get_installed_certificate_ids_response.additional_properties = d
        return get_installed_certificate_ids_response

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
