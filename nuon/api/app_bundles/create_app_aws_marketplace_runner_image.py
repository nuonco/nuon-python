from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_aws_marketplace_runner_image_recorded import ServiceAWSMarketplaceRunnerImageRecorded
from ...models.service_create_aws_marketplace_runner_image_request import ServiceCreateAWSMarketplaceRunnerImageRequest
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    app_id: str,
    *,
    body: ServiceCreateAWSMarketplaceRunnerImageRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/apps/{app_id}/aws-marketplace/runner-images".format(
            app_id=quote(str(app_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse | None:
    if response.status_code == 201:
        response_201 = ServiceAWSMarketplaceRunnerImageRecorded.from_dict(response.json())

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
) -> Response[ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse]:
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
    body: ServiceCreateAWSMarketplaceRunnerImageRequest,
) -> Response[ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse]:
    """record the runner image a seller copied into AWS Marketplace

     Records a runner image the seller copied into their AWS Marketplace container product, and points
    the runners of the app's Marketplace installs at it. Call this only after the container version that
    includes the image is published, because AWS Marketplace images cannot be pulled until the version's
    change set succeeds. Runners switch the next time their container restarts. Installs that are not
    from AWS Marketplace keep the control plane's runner image.

    Args:
        app_id (str):
        body (ServiceCreateAWSMarketplaceRunnerImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse]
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
    body: ServiceCreateAWSMarketplaceRunnerImageRequest,
) -> ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse | None:
    """record the runner image a seller copied into AWS Marketplace

     Records a runner image the seller copied into their AWS Marketplace container product, and points
    the runners of the app's Marketplace installs at it. Call this only after the container version that
    includes the image is published, because AWS Marketplace images cannot be pulled until the version's
    change set succeeds. Runners switch the next time their container restarts. Installs that are not
    from AWS Marketplace keep the control plane's runner image.

    Args:
        app_id (str):
        body (ServiceCreateAWSMarketplaceRunnerImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse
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
    body: ServiceCreateAWSMarketplaceRunnerImageRequest,
) -> Response[ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse]:
    """record the runner image a seller copied into AWS Marketplace

     Records a runner image the seller copied into their AWS Marketplace container product, and points
    the runners of the app's Marketplace installs at it. Call this only after the container version that
    includes the image is published, because AWS Marketplace images cannot be pulled until the version's
    change set succeeds. Runners switch the next time their container restarts. Installs that are not
    from AWS Marketplace keep the control plane's runner image.

    Args:
        app_id (str):
        body (ServiceCreateAWSMarketplaceRunnerImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse]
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
    body: ServiceCreateAWSMarketplaceRunnerImageRequest,
) -> ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse | None:
    """record the runner image a seller copied into AWS Marketplace

     Records a runner image the seller copied into their AWS Marketplace container product, and points
    the runners of the app's Marketplace installs at it. Call this only after the container version that
    includes the image is published, because AWS Marketplace images cannot be pulled until the version's
    change set succeeds. Runners switch the next time their container restarts. Installs that are not
    from AWS Marketplace keep the control plane's runner image.

    Args:
        app_id (str):
        body (ServiceCreateAWSMarketplaceRunnerImageRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAWSMarketplaceRunnerImageRecorded | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            body=body,
        )
    ).parsed
