from typing import Literal, cast

GetMeterValuesSort = Literal["asc", "desc"]

GET_METER_VALUES_SORT_VALUES: set[GetMeterValuesSort] = {
    "asc",
    "desc",
}


def check_get_meter_values_sort(value: str) -> GetMeterValuesSort:
    if value in GET_METER_VALUES_SORT_VALUES:
        return cast(GetMeterValuesSort, value)
    raise TypeError(f"Unexpected value {value!r}. Expected one of {GET_METER_VALUES_SORT_VALUES!r}")
