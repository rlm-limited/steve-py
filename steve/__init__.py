__version__ = "0.3.0"
"""A client library for accessing SteVe REST API Documentation"""

from .client import AuthenticatedClient, Client

__all__ = (
    "AuthenticatedClient",
    "Client",
)
