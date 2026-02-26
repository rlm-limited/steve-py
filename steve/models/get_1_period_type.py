from typing import Literal, cast

Get1PeriodType = Literal["ALL", "FROM_TO", "LAST_10", "LAST_30", "LAST_90", "TODAY"]

GET_1_PERIOD_TYPE_VALUES: set[Get1PeriodType] = {
    "ALL",
    "FROM_TO",
    "LAST_10",
    "LAST_30",
    "LAST_90",
    "TODAY",
}


def check_get_1_period_type(value: str) -> Get1PeriodType:
    if value in GET_1_PERIOD_TYPE_VALUES:
        return cast(Get1PeriodType, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_1_PERIOD_TYPE_VALUES!r}")
