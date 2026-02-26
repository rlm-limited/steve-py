from typing import Literal, cast

Get1Type = Literal["ACTIVE", "ALL", "STOPPED"]

GET_1_TYPE_VALUES: set[Get1Type] = {
    "ACTIVE",
    "ALL",
    "STOPPED",
}


def check_get_1_type(value: str) -> Get1Type:
    if value in GET_1_TYPE_VALUES:
        return cast(Get1Type, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_1_TYPE_VALUES!r}")
