from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.api_error_response import ApiErrorResponse
from ...models.connector_status_response import ConnectorStatusResponse
from typing import cast



def _get_kwargs(
    charge_box_id: str,

) -> dict[str, Any]:
    

    

    

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/chargepoints/{charge_box_id}/connectors/status".format(charge_box_id=quote(str(charge_box_id), safe=""),),
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ApiErrorResponse | list[ConnectorStatusResponse] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = ConnectorStatusResponse.from_dict(response_200_item_data)



            response_200.append(response_200_item)

        return response_200

    if response.status_code == 400:
        response_400 = ApiErrorResponse.from_dict(response.json())



        return response_400

    if response.status_code == 401:
        response_401 = ApiErrorResponse.from_dict(response.json())



        return response_401

    if response.status_code == 404:
        response_404 = ApiErrorResponse.from_dict(response.json())



        return response_404

    if response.status_code == 422:
        response_422 = ApiErrorResponse.from_dict(response.json())



        return response_422

    if response.status_code == 500:
        response_500 = ApiErrorResponse.from_dict(response.json())



        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ApiErrorResponse | list[ConnectorStatusResponse]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    charge_box_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ApiErrorResponse | list[ConnectorStatusResponse]]:
    """  Returns the connector status for all connectors of the specified charge point.
    The status reflects the latest known state reported by the charge point.
    Connectors that have never reported a status are included with null status fields.

    Args:
        charge_box_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | list[ConnectorStatusResponse]]
     """


    kwargs = _get_kwargs(
        charge_box_id=charge_box_id,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    charge_box_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> ApiErrorResponse | list[ConnectorStatusResponse] | None:
    """  Returns the connector status for all connectors of the specified charge point.
    The status reflects the latest known state reported by the charge point.
    Connectors that have never reported a status are included with null status fields.

    Args:
        charge_box_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | list[ConnectorStatusResponse]
     """


    return sync_detailed(
        charge_box_id=charge_box_id,
client=client,

    ).parsed

async def asyncio_detailed(
    charge_box_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> Response[ApiErrorResponse | list[ConnectorStatusResponse]]:
    """  Returns the connector status for all connectors of the specified charge point.
    The status reflects the latest known state reported by the charge point.
    Connectors that have never reported a status are included with null status fields.

    Args:
        charge_box_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | list[ConnectorStatusResponse]]
     """


    kwargs = _get_kwargs(
        charge_box_id=charge_box_id,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    charge_box_id: str,
    *,
    client: AuthenticatedClient | Client,

) -> ApiErrorResponse | list[ConnectorStatusResponse] | None:
    """  Returns the connector status for all connectors of the specified charge point.
    The status reflects the latest known state reported by the charge point.
    Connectors that have never reported a status are included with null status fields.

    Args:
        charge_box_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | list[ConnectorStatusResponse]
     """


    return (await asyncio_detailed(
        charge_box_id=charge_box_id,
client=client,

    )).parsed
