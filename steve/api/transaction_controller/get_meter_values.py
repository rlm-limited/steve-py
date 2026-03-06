from http import HTTPStatus
from typing import Any, cast
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...types import Response, UNSET
from ... import errors

from ...models.api_error_response import ApiErrorResponse
from ...models.get_meter_values_sort import check_get_meter_values_sort
from ...models.get_meter_values_sort import GetMeterValuesSort
from ...models.meter_value_dto import MeterValueDto
from ...types import UNSET, Unset
from typing import cast



def _get_kwargs(
    transaction_id: int,
    *,
    size: int | Unset = UNSET,
    sort: GetMeterValuesSort | Unset = 'desc',

) -> dict[str, Any]:
    

    

    params: dict[str, Any] = {}

    params["size"] = size

    json_sort: str | Unset = UNSET
    if not isinstance(sort, Unset):
        json_sort = sort

    params["sort"] = json_sort


    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}


    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/api/v1/transactions/{transaction_id}/metervalues".format(transaction_id=quote(str(transaction_id), safe=""),),
        "params": params,
    }


    return _kwargs



def _parse_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> ApiErrorResponse | list[MeterValueDto] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in (_response_200):
            response_200_item = MeterValueDto.from_dict(response_200_item_data)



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


def _build_response(*, client: AuthenticatedClient | Client, response: httpx.Response) -> Response[ApiErrorResponse | list[MeterValueDto]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    transaction_id: int,
    *,
    client: AuthenticatedClient | Client,
    size: int | Unset = UNSET,
    sort: GetMeterValuesSort | Unset = 'desc',

) -> Response[ApiErrorResponse | list[MeterValueDto]]:
    """  Returns the meter values for a single transaction.
    Allows specifying the number of values to return and the sort order (by timestamp).

    Args:
        transaction_id (int):
        size (int | Unset):
        sort (GetMeterValuesSort | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | list[MeterValueDto]]
     """


    kwargs = _get_kwargs(
        transaction_id=transaction_id,
size=size,
sort=sort,

    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)

def sync(
    transaction_id: int,
    *,
    client: AuthenticatedClient | Client,
    size: int | Unset = UNSET,
    sort: GetMeterValuesSort | Unset = 'desc',

) -> ApiErrorResponse | list[MeterValueDto] | None:
    """  Returns the meter values for a single transaction.
    Allows specifying the number of values to return and the sort order (by timestamp).

    Args:
        transaction_id (int):
        size (int | Unset):
        sort (GetMeterValuesSort | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | list[MeterValueDto]
     """


    return sync_detailed(
        transaction_id=transaction_id,
client=client,
size=size,
sort=sort,

    ).parsed

async def asyncio_detailed(
    transaction_id: int,
    *,
    client: AuthenticatedClient | Client,
    size: int | Unset = UNSET,
    sort: GetMeterValuesSort | Unset = 'desc',

) -> Response[ApiErrorResponse | list[MeterValueDto]]:
    """  Returns the meter values for a single transaction.
    Allows specifying the number of values to return and the sort order (by timestamp).

    Args:
        transaction_id (int):
        size (int | Unset):
        sort (GetMeterValuesSort | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiErrorResponse | list[MeterValueDto]]
     """


    kwargs = _get_kwargs(
        transaction_id=transaction_id,
size=size,
sort=sort,

    )

    response = await client.get_async_httpx_client().request(
        **kwargs
    )

    return _build_response(client=client, response=response)

async def asyncio(
    transaction_id: int,
    *,
    client: AuthenticatedClient | Client,
    size: int | Unset = UNSET,
    sort: GetMeterValuesSort | Unset = 'desc',

) -> ApiErrorResponse | list[MeterValueDto] | None:
    """  Returns the meter values for a single transaction.
    Allows specifying the number of values to return and the sort order (by timestamp).

    Args:
        transaction_id (int):
        size (int | Unset):
        sort (GetMeterValuesSort | Unset):  Default: 'desc'.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiErrorResponse | list[MeterValueDto]
     """


    return (await asyncio_detailed(
        transaction_id=transaction_id,
client=client,
size=size,
sort=sort,

    )).parsed
