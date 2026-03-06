from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.success_response_install_certificate_status_enum_type_response import check_success_response_install_certificate_status_enum_type_response
from ..models.success_response_install_certificate_status_enum_type_response import SuccessResponseInstallCertificateStatusEnumTypeResponse
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="SuccessResponseInstallCertificateStatusEnumType")



@_attrs_define
class SuccessResponseInstallCertificateStatusEnumType:
    """ 
        Attributes:
            charge_box_id (str | Unset):
            response (SuccessResponseInstallCertificateStatusEnumTypeResponse | Unset):
     """

    charge_box_id: str | Unset = UNSET
    response: SuccessResponseInstallCertificateStatusEnumTypeResponse | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        charge_box_id = self.charge_box_id

        response: str | Unset = UNSET
        if not isinstance(self.response, Unset):
            response = self.response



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
        d = dict(src_dict)
        charge_box_id = d.pop("chargeBoxId", UNSET)

        _response = d.pop("response", UNSET)
        response: SuccessResponseInstallCertificateStatusEnumTypeResponse | Unset
        if isinstance(_response,  Unset):
            response = UNSET
        else:
            response = check_success_response_install_certificate_status_enum_type_response(_response)




        success_response_install_certificate_status_enum_type = cls(
            charge_box_id=charge_box_id,
            response=response,
        )


        success_response_install_certificate_status_enum_type.additional_properties = d
        return success_response_install_certificate_status_enum_type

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
