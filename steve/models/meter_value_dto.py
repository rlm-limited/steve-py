from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="MeterValueDto")



@_attrs_define
class MeterValueDto:
    """ Represents a single meter value reading during a transaction.

        Attributes:
            timestamp (datetime.datetime): The timestamp of the meter value reading. Example: 2023-10-27T10:00:00Z.
            value (str): The value of the reading. Example: 1500.0.
            location (str | Unset): The location of the measurement. Example: Outlet.
            measurand (str | Unset): The type of measurement. Example: Energy.Active.Import.Register.
            unit (str | Unset): The unit of the reading. Example: Wh.
     """

    timestamp: datetime.datetime
    value: str
    location: str | Unset = UNSET
    measurand: str | Unset = UNSET
    unit: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        timestamp = self.timestamp.isoformat()

        value = self.value

        location = self.location

        measurand = self.measurand

        unit = self.unit


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
            "timestamp": timestamp,
            "value": value,
        })
        if location is not UNSET:
            field_dict["location"] = location
        if measurand is not UNSET:
            field_dict["measurand"] = measurand
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        timestamp = isoparse(d.pop("timestamp"))




        value = d.pop("value")

        location = d.pop("location", UNSET)

        measurand = d.pop("measurand", UNSET)

        unit = d.pop("unit", UNSET)

        meter_value_dto = cls(
            timestamp=timestamp,
            value=value,
            location=location,
            measurand=measurand,
            unit=unit,
        )


        meter_value_dto.additional_properties = d
        return meter_value_dto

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
