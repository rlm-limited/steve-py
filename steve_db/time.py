"""Datetime helpers. The session time zone is UTC (see database.py)."""

from datetime import datetime, timezone


def utc(value: datetime | None) -> datetime | None:
    """Datetimes come back naive but in UTC."""
    if value is None:
        return None
    return value if value.tzinfo else value.replace(tzinfo=timezone.utc)


def naive_utc(value: datetime) -> datetime:
    """Query parameters in UTC without tzinfo, matching the session time zone."""
    if value.tzinfo is not None:
        value = value.astimezone(timezone.utc)
    return value.replace(tzinfo=None)
