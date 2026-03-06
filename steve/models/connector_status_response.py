from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, BinaryIO, TextIO, TYPE_CHECKING, Generator

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

from ..models.connector_status_response_status import check_connector_status_response_status
from ..models.connector_status_response_status import ConnectorStatusResponseStatus
from ..types import UNSET, Unset
from dateutil.parser import isoparse
from typing import cast
import datetime






T = TypeVar("T", bound="ConnectorStatusResponse")



@_attrs_define
class ConnectorStatusResponse:
    """ 
        Attributes:
            charge_box_id (str | Unset):
            charge_box_pk (int | Unset):
            connector_id (int | Unset):
            error_code (str | Unset):
            json_and_disconnected (bool | Unset):
            ocpp_protocol (str | Unset):
            status (ConnectorStatusResponseStatus | Unset):
            status_timestamp (datetime.datetime | Unset):
            time_stamp (str | Unset):
     """

    charge_box_id: str | Unset = UNSET
    charge_box_pk: int | Unset = UNSET
    connector_id: int | Unset = UNSET
    error_code: str | Unset = UNSET
    json_and_disconnected: bool | Unset = UNSET
    ocpp_protocol: str | Unset = UNSET
    status: ConnectorStatusResponseStatus | Unset = UNSET
    status_timestamp: datetime.datetime | Unset = UNSET
    time_stamp: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)





    def to_dict(self) -> dict[str, Any]:
        charge_box_id = self.charge_box_id

        charge_box_pk = self.charge_box_pk

        connector_id = self.connector_id

        error_code = self.error_code

        json_and_disconnected = self.json_and_disconnected

        ocpp_protocol = self.ocpp_protocol

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status


        status_timestamp: str | Unset = UNSET
        if not isinstance(self.status_timestamp, Unset):
            status_timestamp = self.status_timestamp.isoformat()

        time_stamp = self.time_stamp


        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({
        })
        if charge_box_id is not UNSET:
            field_dict["chargeBoxId"] = charge_box_id
        if charge_box_pk is not UNSET:
            field_dict["chargeBoxPk"] = charge_box_pk
        if connector_id is not UNSET:
            field_dict["connectorId"] = connector_id
        if error_code is not UNSET:
            field_dict["errorCode"] = error_code
        if json_and_disconnected is not UNSET:
            field_dict["jsonAndDisconnected"] = json_and_disconnected
        if ocpp_protocol is not UNSET:
            field_dict["ocppProtocol"] = ocpp_protocol
        if status is not UNSET:
            field_dict["status"] = status
        if status_timestamp is not UNSET:
            field_dict["statusTimestamp"] = status_timestamp
        if time_stamp is not UNSET:
            field_dict["timeStamp"] = time_stamp

        return field_dict



    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        charge_box_id = d.pop("chargeBoxId", UNSET)

        charge_box_pk = d.pop("chargeBoxPk", UNSET)

        connector_id = d.pop("connectorId", UNSET)

        error_code = d.pop("errorCode", UNSET)

        json_and_disconnected = d.pop("jsonAndDisconnected", UNSET)

        ocpp_protocol = d.pop("ocppProtocol", UNSET)

        _status = d.pop("status", UNSET)
        status: ConnectorStatusResponseStatus | Unset
        if isinstance(_status, Unset) or _status is None:
            status = UNSET
        else:
            status = check_connector_status_response_status(_status)




        _status_timestamp = d.pop("statusTimestamp", UNSET)
        status_timestamp: datetime.datetime | Unset
        if isinstance(_status_timestamp, Unset) or _status_timestamp is None:
            status_timestamp = UNSET
        else:
            status_timestamp = isoparse(_status_timestamp)




        time_stamp = d.pop("timeStamp", UNSET)

        connector_status_response = cls(
            charge_box_id=charge_box_id,
            charge_box_pk=charge_box_pk,
            connector_id=connector_id,
            error_code=error_code,
            json_and_disconnected=json_and_disconnected,
            ocpp_protocol=ocpp_protocol,
            status=status,
            status_timestamp=status_timestamp,
            time_stamp=time_stamp,
        )


        connector_status_response.additional_properties = d
        return connector_status_response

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
