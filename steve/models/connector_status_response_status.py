from typing import Literal, cast

ConnectorStatusResponseStatus = Literal['AVAILABLE', 'CHARGING', 'FAULTED', 'FINISHING', 'PREPARING', 'RESERVED', 'SUSPENDEV', 'SUSPENDEVSE', 'UNAVAILABLE']

CONNECTOR_STATUS_RESPONSE_STATUS_VALUES: set[ConnectorStatusResponseStatus] = { 'AVAILABLE', 'CHARGING', 'FAULTED', 'FINISHING', 'PREPARING', 'RESERVED', 'SUSPENDEV', 'SUSPENDEVSE', 'UNAVAILABLE',  }

def check_connector_status_response_status(value: str) -> ConnectorStatusResponseStatus:
    upper = value.upper()
    if upper in CONNECTOR_STATUS_RESPONSE_STATUS_VALUES:
        return cast(ConnectorStatusResponseStatus, upper)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {CONNECTOR_STATUS_RESPONSE_STATUS_VALUES!r}")
