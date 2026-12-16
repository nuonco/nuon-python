from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.awsmarketplace_change_set import AwsmarketplaceChangeSet
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    app_id: str,
    change_set_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/apps/{app_id}/aws-marketplace/change-sets/{change_set_id}".format(
            app_id=quote(str(app_id), safe=""),
            change_set_id=quote(str(change_set_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AwsmarketplaceChangeSet | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = AwsmarketplaceChangeSet.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = StderrErrResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = StderrErrResponse.from_dict(response.json())

        return response_404

    if response.status_code == 500:
        response_500 = StderrErrResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AwsmarketplaceChangeSet | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    change_set_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[AwsmarketplaceChangeSet | StderrErrResponse]:
    """get an AWS Marketplace change set

     Returns the status of a change set started for the app's AWS Marketplace products.

    Args:
        app_id (str):
        change_set_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsmarketplaceChangeSet | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        change_set_id=change_set_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    change_set_id: str,
    *,
    client: AuthenticatedClient,
) -> AwsmarketplaceChangeSet | StderrErrResponse | None:
    """get an AWS Marketplace change set

     Returns the status of a change set started for the app's AWS Marketplace products.

    Args:
        app_id (str):
        change_set_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsmarketplaceChangeSet | StderrErrResponse
    """

    return sync_detailed(
        app_id=app_id,
        change_set_id=change_set_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    change_set_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[AwsmarketplaceChangeSet | StderrErrResponse]:
    """get an AWS Marketplace change set

     Returns the status of a change set started for the app's AWS Marketplace products.

    Args:
        app_id (str):
        change_set_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AwsmarketplaceChangeSet | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        change_set_id=change_set_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    change_set_id: str,
    *,
    client: AuthenticatedClient,
) -> AwsmarketplaceChangeSet | StderrErrResponse | None:
    """get an AWS Marketplace change set

     Returns the status of a change set started for the app's AWS Marketplace products.

    Args:
        app_id (str):
        change_set_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AwsmarketplaceChangeSet | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            change_set_id=change_set_id,
            client=client,
        )
    ).parsed
