from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.api_error_response import ApiErrorResponse
from ...models.ocpp_tag_form import OcppTagForm
from ...models.ocpp_tag_overview import OcppTagOverview
from ...types import Response


def _get_kwargs(
    ocpp_tag_pk: int,
    *,
    body: OcppTagForm,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/api/v1/ocppTags/{ocpp_tag_pk}".format(
            ocpp_tag_pk=quote(str(ocpp_tag_pk), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiErrorResponse | OcppTagOverview | None:
    if response.status_code == 200:
        response_200 = OcppTagOverview.from_dict(response.json())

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


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiErrorResponse | OcppTagOverview]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    ocpp_tag_pk: int,
    *,
    client: AuthenticatedClient | Client,
    body: OcppTagForm,
) -> Response[ApiErrorResponse | OcppTagOverview]:
    """Updates an existing Ocpp Tag with the provided parameters.

    Args:
        ocpp_tag_pk (int):
        body (OcppTagForm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | OcppTagOverview]
    """

    kwargs = _get_kwargs(
        ocpp_tag_pk=ocpp_tag_pk,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    ocpp_tag_pk: int,
    *,
    client: AuthenticatedClient | Client,
    body: OcppTagForm,
) -> ApiErrorResponse | OcppTagOverview | None:
    """Updates an existing Ocpp Tag with the provided parameters.

    Args:
        ocpp_tag_pk (int):
        body (OcppTagForm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | OcppTagOverview
    """

    return sync_detailed(
        ocpp_tag_pk=ocpp_tag_pk,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    ocpp_tag_pk: int,
    *,
    client: AuthenticatedClient | Client,
    body: OcppTagForm,
) -> Response[ApiErrorResponse | OcppTagOverview]:
    """Updates an existing Ocpp Tag with the provided parameters.

    Args:
        ocpp_tag_pk (int):
        body (OcppTagForm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | OcppTagOverview]
    """

    kwargs = _get_kwargs(
        ocpp_tag_pk=ocpp_tag_pk,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    ocpp_tag_pk: int,
    *,
    client: AuthenticatedClient | Client,
    body: OcppTagForm,
) -> ApiErrorResponse | OcppTagOverview | None:
    """Updates an existing Ocpp Tag with the provided parameters.

    Args:
        ocpp_tag_pk (int):
        body (OcppTagForm):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | OcppTagOverview
    """

    return (
        await asyncio_detailed(
            ocpp_tag_pk=ocpp_tag_pk,
            client=client,
            body=body,
        )
    ).parsed
