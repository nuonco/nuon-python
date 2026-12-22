from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_aws_marketplace_launch import ServiceAWSMarketplaceLaunch
from ...models.service_launch_aws_marketplace_subscription_request import ServiceLaunchAWSMarketplaceSubscriptionRequest
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    app_id: str,
    *,
    body: ServiceLaunchAWSMarketplaceSubscriptionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/apps/{app_id}/aws-marketplace/launch".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceAWSMarketplaceLaunch | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = ServiceAWSMarketplaceLaunch.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = StderrErrResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = StderrErrResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = StderrErrResponse.from_dict(response.json())

        return response_403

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
) -> Response[ServiceAWSMarketplaceLaunch | StderrErrResponse]:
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
    body: ServiceLaunchAWSMarketplaceSubscriptionRequest,
) -> Response[ServiceAWSMarketplaceLaunch | StderrErrResponse]:
    """launch an AWS Marketplace subscription

     Verifies an AWS Marketplace registration token and agreement with the app's seller connection, then
    reports how far the agreement's install got. While status is inputs_required, send inputs to save
    them and start the deploy. A failed deploy returns to inputs_required, and sending inputs then
    starts a new deploy, so send them only when the buyer asks to. Inputs sent in any other status are
    ignored.

    Args:
        app_id (str):
        body (ServiceLaunchAWSMarketplaceSubscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAWSMarketplaceLaunch | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceLaunchAWSMarketplaceSubscriptionRequest,
) -> ServiceAWSMarketplaceLaunch | StderrErrResponse | None:
    """launch an AWS Marketplace subscription

     Verifies an AWS Marketplace registration token and agreement with the app's seller connection, then
    reports how far the agreement's install got. While status is inputs_required, send inputs to save
    them and start the deploy. A failed deploy returns to inputs_required, and sending inputs then
    starts a new deploy, so send them only when the buyer asks to. Inputs sent in any other status are
    ignored.

    Args:
        app_id (str):
        body (ServiceLaunchAWSMarketplaceSubscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAWSMarketplaceLaunch | StderrErrResponse
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceLaunchAWSMarketplaceSubscriptionRequest,
) -> Response[ServiceAWSMarketplaceLaunch | StderrErrResponse]:
    """launch an AWS Marketplace subscription

     Verifies an AWS Marketplace registration token and agreement with the app's seller connection, then
    reports how far the agreement's install got. While status is inputs_required, send inputs to save
    them and start the deploy. A failed deploy returns to inputs_required, and sending inputs then
    starts a new deploy, so send them only when the buyer asks to. Inputs sent in any other status are
    ignored.

    Args:
        app_id (str):
        body (ServiceLaunchAWSMarketplaceSubscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAWSMarketplaceLaunch | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceLaunchAWSMarketplaceSubscriptionRequest,
) -> ServiceAWSMarketplaceLaunch | StderrErrResponse | None:
    """launch an AWS Marketplace subscription

     Verifies an AWS Marketplace registration token and agreement with the app's seller connection, then
    reports how far the agreement's install got. While status is inputs_required, send inputs to save
    them and start the deploy. A failed deploy returns to inputs_required, and sending inputs then
    starts a new deploy, so send them only when the buyer asks to. Inputs sent in any other status are
    ignored.

    Args:
        app_id (str):
        body (ServiceLaunchAWSMarketplaceSubscriptionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAWSMarketplaceLaunch | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
