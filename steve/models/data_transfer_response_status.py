from typing import Literal, cast

DataTransferResponseStatus = Literal["Accepted", "Rejected", "UnknownMessageId", "UnknownVendorId"]

DATA_TRANSFER_RESPONSE_STATUS_VALUES: set[DataTransferResponseStatus] = {
    "Accepted",
    "Rejected",
    "UnknownMessageId",
    "UnknownVendorId",
}


def check_data_transfer_response_status(value: str) -> DataTransferResponseStatus:
    if value in DATA_TRANSFER_RESPONSE_STATUS_VALUES:
        return cast(DataTransferResponseStatus, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {DATA_TRANSFER_RESPONSE_STATUS_VALUES!r}")
