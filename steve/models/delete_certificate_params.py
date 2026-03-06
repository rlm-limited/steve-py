from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from typing import cast






T = TypeVar("T", bound="DeleteCertificateParams")



@_attrs_define
class DeleteCertificateParams:
    """ 
        Attributes:
            charge_box_id_list (list[str]): Should contain exactly 1 element
            installed_certificate_id (int):
     """

    charge_box_id_list: list[str]
    installed_certificate_id: int
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        charge_box_id_list = self.charge_box_id_list



        installed_certificate_id = self.installed_certificate_id


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "chargeBoxIdList": charge_box_id_list,
            "installedCertificateId": installed_certificate_id,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        charge_box_id_list = cast(list[str], d.pop("chargeBoxIdList"))


        installed_certificate_id = d.pop("installedCertificateId")

        delete_certificate_params = cls(
            charge_box_id_list=charge_box_id_list,
            installed_certificate_id=installed_certificate_id,
        )


        delete_certificate_params.additional_properties = d
        return delete_certificate_params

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
