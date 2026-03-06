from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from typing import cast

if TYPE_CHECKING:
  from ..models.get_installed_certificate_ids_response import GetInstalledCertificateIdsResponse





T = TypeVar("T", bound="SuccessResponseGetInstalledCertificateIdsResponse")



@_attrs_define
class SuccessResponseGetInstalledCertificateIdsResponse:
    """ 
        Attributes:
            charge_box_id (str | Unset):
            response (GetInstalledCertificateIdsResponse | Unset):
     """

    charge_box_id: str | Unset = UNSET
    response: GetInstalledCertificateIdsResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        from ..models.get_installed_certificate_ids_response import GetInstalledCertificateIdsResponse
        charge_box_id = self.charge_box_id

        response: dict[str, Any] | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response.to_dict()


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if charge_box_id is not UNSET:
            field_dict["chargeBoxId"] = charge_box_id
        if response is not UNSET:
            field_dict["response"] = response

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.get_installed_certificate_ids_response import GetInstalledCertificateIdsResponse
        d = dict(src_dict)
        charge_box_id = d.pop("chargeBoxId", UNSET)

        _response = d.pop("response", UNSET)
        response: GetInstalledCertificateIdsResponse | Unset
        if isinstance(_response,  Unset):
            response = UNSET
        else:
            response = GetInstalledCertificateIdsResponse.from_dict(_response)




        success_response_get_installed_certificate_ids_response = cls(
            charge_box_id=charge_box_id,
            response=response,
        )


        success_response_get_installed_certificate_ids_response.additional_properties = d
        return success_response_get_installed_certificate_ids_response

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
