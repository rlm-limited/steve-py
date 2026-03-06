from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.api_error_response import ApiErrorResponse
from ...models.clear_charging_profile_params import ClearChargingProfileParams
from ...models.ocpp_operation_response_clear_charging_profile_status import OcppOperationResponseClearChargingProfileStatus
from typing import cast



def _get_kwargs(
    *,
    body: ClearChargingProfileParams,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/operations/ClearChargingProfile",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus | None:
    if response.status_code == 200:
        response_200 = OcppOperationResponseClearChargingProfileStatus.from_dict(response.json())



        return response_200

    if response.status_code == 400:
        response_400 = ApiErrorResponse.from_dict(response.json())



        return response_400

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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClearChargingProfileParams,

) -> Response[ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus]:
    """ 
    Args:
        body (ClearChargingProfileParams):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    *,
    client: AuthenticatedClient | Client,
    body: ClearChargingProfileParams,

) -> ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus | None:
    """ 
    Args:
        body (ClearChargingProfileParams):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: ClearChargingProfileParams,

) -> Response[ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus]:
    """ 
    Args:
        body (ClearChargingProfileParams):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus]
     """


    kwargs = _get_kwargs(
        body=body,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: ClearChargingProfileParams,

) -> ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus | None:
    """ 
    Args:
        body (ClearChargingProfileParams):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | OcppOperationResponseClearChargingProfileStatus
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
