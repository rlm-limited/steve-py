"""
One entry point to a SteVe install: reads from its database, commands through its REST API.

    from steve_sdk import SteveSDK
    sdk = SteveSDK(
        base_url="https://steve.example/",       # REST API
        username="...", password="...",          # or api_key_header/api_key
        db_url="mysql+pymysql://ev_ro:...@replica:3306/stevedb",
    )
    sdk.db.chargers()                            # read: SteVe database
    sdk.commands.remote_stop("CP-1", 1201)       # write: SteVe REST API

The rule: nothing ever writes to SteVe's database. A database write would never
reach the charger; SteVe holds the charger's websocket and must send the command.
"""

from base64 import b64encode

from steve import Client
from steve_sdk.commands import CommandResult, Commands

__all__ = ["SteveSDK", "Commands", "CommandResult", "DatabaseNotConfigured"]


class DatabaseNotConfigured(RuntimeError):
    """A read was asked for but this SDK has no `db_url`."""


class SteveSDK:
    def __init__(
        self,
        base_url: str,
        username: str | None = None,
        password: str | None = None,
        api_key_header: str | None = None,
        api_key: str | None = None,
        db_url: str | None = None,
        online_after_seconds: int = 600,
        timeout_s: float = 20.0,
    ) -> None:
        headers = {}
        if username is not None and password is not None:
            headers["Authorization"] = "Basic " + b64encode(f"{username}:{password}".encode()).decode()
        if api_key_header and api_key:
            headers[api_key_header] = api_key
        self.rest = Client(base_url=base_url, headers=headers, timeout=_timeout(timeout_s), raise_on_unexpected_status=False)
        self.commands = Commands(self.rest)
        self._db = None
        if db_url:
            # Imported lazily so REST-only users do not need the `db` extra.
            from steve_db import SteveDB

            self._db = SteveDB(db_url, online_after_seconds=online_after_seconds)

    @property
    def db(self):
        """The read side (steve_db.SteveDB). Raises DatabaseNotConfigured without a db_url."""
        if self._db is None:
            raise DatabaseNotConfigured("This SteVe SDK has no db_url; reads need the SteVe database")
        return self._db

    @property
    def has_db(self) -> bool:
        return self._db is not None


def _timeout(seconds: float):
    import httpx

    return httpx.Timeout(seconds)
