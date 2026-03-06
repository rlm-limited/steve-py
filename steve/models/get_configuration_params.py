from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.configuration_key_enum_read_keys import check_configuration_key_enum_read_keys
from ..models.configuration_key_enum_read_keys import ConfigurationKeyEnumReadKeys
from ..types import UNSET, Unset
from typing import cast






T = TypeVar("T", bound="GetConfigurationParams")



@_attrs_define
class GetConfigurationParams:
    """ 
        Attributes:
            charge_box_id_list (list[str]): Should contain at least 1 element
            comma_separated_custom_conf_keys (str | Unset): Comma separated sequence of Custom Configuration Keys
            conf_key_list (ConfigurationKeyEnumReadKeys | Unset):
     """

    charge_box_id_list: list[str]
    comma_separated_custom_conf_keys: str | Unset = UNSET
    conf_key_list: ConfigurationKeyEnumReadKeys | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        charge_box_id_list = self.charge_box_id_list



        comma_separated_custom_conf_keys = self.comma_separated_custom_conf_keys

        conf_key_list: str | Unset = UNSET
        if not isinstance(self.conf_key_list, Unset):
            conf_key_list = self.conf_key_list



        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "chargeBoxIdList": charge_box_id_list,
        })
        if comma_separated_custom_conf_keys is not UNSET:
            field_dict["commaSeparatedCustomConfKeys"] = comma_separated_custom_conf_keys
        if conf_key_list is not UNSET:
            field_dict["confKeyList"] = conf_key_list

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        charge_box_id_list = cast(list[str], d.pop("chargeBoxIdList"))


        comma_separated_custom_conf_keys = d.pop("commaSeparatedCustomConfKeys", UNSET)

        _conf_key_list = d.pop("confKeyList", UNSET)
        conf_key_list: ConfigurationKeyEnumReadKeys | Unset
        if isinstance(_conf_key_list,  Unset):
            conf_key_list = UNSET
        else:
            conf_key_list = check_configuration_key_enum_read_keys(_conf_key_list)




        get_configuration_params = cls(
            charge_box_id_list=charge_box_id_list,
            comma_separated_custom_conf_keys=comma_separated_custom_conf_keys,
            conf_key_list=conf_key_list,
        )


        get_configuration_params.additional_properties = d
        return get_configuration_params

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
