from typing import Literal, cast

ExtendedTriggerMessageParamsTriggerMessage = Literal[
    "BootNotification",
    "FirmwareStatusNotification",
    "Heartbeat",
    "LogStatusNotification",
    "MeterValues",
    "SignChargePointCertificate",
    "StatusNotification",
]

EXTENDED_TRIGGER_MESSAGE_PARAMS_TRIGGER_MESSAGE_VALUES: set[ExtendedTriggerMessageParamsTriggerMessage] = {
    "BootNotification",
    "FirmwareStatusNotification",
    "Heartbeat",
    "LogStatusNotification",
    "MeterValues",
    "SignChargePointCertificate",
    "StatusNotification",
}


def check_extended_trigger_message_params_trigger_message(value: str) -> ExtendedTriggerMessageParamsTriggerMessage:
    if value in EXTENDED_TRIGGER_MESSAGE_PARAMS_TRIGGER_MESSAGE_VALUES:
        return cast(ExtendedTriggerMessageParamsTriggerMessage, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EXTENDED_TRIGGER_MESSAGE_PARAMS_TRIGGER_MESSAGE_VALUES!r}"
    )
