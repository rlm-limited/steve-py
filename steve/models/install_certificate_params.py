from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.install_certificate_params_certificate_type import check_install_certificate_params_certificate_type
from ..models.install_certificate_params_certificate_type import InstallCertificateParamsCertificateType
from typing import cast






T = TypeVar("T", bound="InstallCertificateParams")



@_attrs_define
class InstallCertificateParams:
    """ Parameters for installing a certificate on charge points

        Attributes:
            certificate (str): PEM-encoded X.509 certificate
            certificate_type (InstallCertificateParamsCertificateType): Type of certificate to install
            charge_box_id_list (list[str]): Should contain at least 1 element
     """

    certificate: str
    certificate_type: InstallCertificateParamsCertificateType
    charge_box_id_list: list[str]
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        certificate = self.certificate

        certificate_type: str = self.certificate_type

        charge_box_id_list = self.charge_box_id_list




        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "certificate": certificate,
            "certificateType": certificate_type,
            "chargeBoxIdList": charge_box_id_list,
        })

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        certificate = d.pop("certificate")

        certificate_type = check_install_certificate_params_certificate_type(d.pop("certificateType"))




        charge_box_id_list = cast(list[str], d.pop("chargeBoxIdList"))


        install_certificate_params = cls(
            certificate=certificate,
            certificate_type=certificate_type,
            charge_box_id_list=charge_box_id_list,
        )


        install_certificate_params.additional_properties = d
        return install_certificate_params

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
