from typing import Literal, cast

ClearChargingProfileParamsChargingProfilePurpose = Literal["ChargePointMaxProfile", "TxDefaultProfile", "TxProfile"]

CLEAR_CHARGING_PROFILE_PARAMS_CHARGING_PROFILE_PURPOSE_VALUES: set[ClearChargingProfileParamsChargingProfilePurpose] = {
    "ChargePointMaxProfile",
    "TxDefaultProfile",
    "TxProfile",
}


def check_clear_charging_profile_params_charging_profile_purpose(
    value: str,
) -> ClearChargingProfileParamsChargingProfilePurpose:
    if value in CLEAR_CHARGING_PROFILE_PARAMS_CHARGING_PROFILE_PURPOSE_VALUES:
        return cast(ClearChargingProfileParamsChargingProfilePurpose, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CLEAR_CHARGING_PROFILE_PARAMS_CHARGING_PROFILE_PURPOSE_VALUES!r}"
    )
