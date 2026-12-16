from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_app_aws_marketplace_listing import AppAppAWSMarketplaceListing
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    app_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/apps/{app_id}/aws-marketplace/listing".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppAppAWSMarketplaceListing | StderrErrResponse | None:
    if response.status_code == 201:
        response_201 = AppAppAWSMarketplaceListing.from_dict(response.json())

        return response_201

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
) -> Response[AppAppAWSMarketplaceListing | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[AppAppAWSMarketplaceListing | StderrErrResponse]:
    """create the AWS Marketplace listing from app config

     Creates the SaaS product described by the app's aws_marketplace.listing config, with a Quick Launch
    delivery option and a free contract offer, in one AWS Marketplace change set. The listing is Limited
    to the allowlist. After it exists, each app sync brings it back in line with config.

    Args:
        app_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppAppAWSMarketplaceListing | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    *,
    client: AuthenticatedClient,
) -> AppAppAWSMarketplaceListing | StderrErrResponse | None:
    """create the AWS Marketplace listing from app config

     Creates the SaaS product described by the app's aws_marketplace.listing config, with a Quick Launch
    delivery option and a free contract offer, in one AWS Marketplace change set. The listing is Limited
    to the allowlist. After it exists, each app sync brings it back in line with config.

    Args:
        app_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppAppAWSMarketplaceListing | StderrErrResponse
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[AppAppAWSMarketplaceListing | StderrErrResponse]:
    """create the AWS Marketplace listing from app config

     Creates the SaaS product described by the app's aws_marketplace.listing config, with a Quick Launch
    delivery option and a free contract offer, in one AWS Marketplace change set. The listing is Limited
    to the allowlist. After it exists, each app sync brings it back in line with config.

    Args:
        app_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppAppAWSMarketplaceListing | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    *,
    client: AuthenticatedClient,
) -> AppAppAWSMarketplaceListing | StderrErrResponse | None:
    """create the AWS Marketplace listing from app config

     Creates the SaaS product described by the app's aws_marketplace.listing config, with a Quick Launch
    delivery option and a free contract offer, in one AWS Marketplace change set. The listing is Limited
    to the allowlist. After it exists, each app sync brings it back in line with config.

    Args:
        app_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppAppAWSMarketplaceListing | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
        )
    ).parsed
