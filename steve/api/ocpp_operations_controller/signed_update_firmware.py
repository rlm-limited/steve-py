from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.api_error_response import ApiErrorResponse
from ...models.ocpp_operation_response_update_firmware_status_enum_type import OcppOperationResponseUpdateFirmwareStatusEnumType
from ...models.signed_update_firmware_params import SignedUpdateFirmwareParams
from typing import cast



def _get_kwargs(
    *,
    body: SignedUpdateFirmwareParams,

) -> dict[str, Any]:
    headers: dict[str, Any] = {}


    

    

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/api/v1/operations/SignedUpdateFirmware",
    }

    _kwargs["json"] = body.to_dict()


    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType | None:
    if response.status_code == 200:
        response_200 = OcppOperationResponseUpdateFirmwareStatusEnumType.from_dict(response.json())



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SignedUpdateFirmwareParams,

) -> Response[ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType]:
    """  As specified in <i>Improved security for OCPP 1.6-J</i> white paper.
    Request ID will be set automatically by backend.
    Once this operation is triggered at a station, it will send status notifications about the progress
    and result.

    Args:
        body (SignedUpdateFirmwareParams): Parameters for signed firmware update with
            cryptographic verification

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType]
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
    body: SignedUpdateFirmwareParams,

) -> ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType | None:
    """  As specified in <i>Improved security for OCPP 1.6-J</i> white paper.
    Request ID will be set automatically by backend.
    Once this operation is triggered at a station, it will send status notifications about the progress
    and result.

    Args:
        body (SignedUpdateFirmwareParams): Parameters for signed firmware update with
            cryptographic verification

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType
     """


    return sync_detailed(
        client=client,
body=body,

    ).parsed

async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: SignedUpdateFirmwareParams,

) -> Response[ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType]:
    """  As specified in <i>Improved security for OCPP 1.6-J</i> white paper.
    Request ID will be set automatically by backend.
    Once this operation is triggered at a station, it will send status notifications about the progress
    and result.

    Args:
        body (SignedUpdateFirmwareParams): Parameters for signed firmware update with
            cryptographic verification

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType]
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
    body: SignedUpdateFirmwareParams,

) -> ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType | None:
    """  As specified in <i>Improved security for OCPP 1.6-J</i> white paper.
    Request ID will be set automatically by backend.
    Once this operation is triggered at a station, it will send status notifications about the progress
    and result.

    Args:
        body (SignedUpdateFirmwareParams): Parameters for signed firmware update with
            cryptographic verification

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | OcppOperationResponseUpdateFirmwareStatusEnumType
     """


    return (await asyncio_detailed(
        client=client,
body=body,

    )).parsed
