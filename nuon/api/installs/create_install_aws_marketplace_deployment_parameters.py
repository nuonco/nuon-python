from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_aws_marketplace_deployment_parameters import ServiceAWSMarketplaceDeploymentParameters
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    install_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/installs/{install_id}/aws-marketplace-deployment-parameters".format(
            install_id=quote(str(install_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse | None:
    if response.status_code == 201:
        response_201 = ServiceAWSMarketplaceDeploymentParameters.from_dict(response.json())

        return response_201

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
) -> Response[ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    install_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse]:
    """create the AWS Marketplace deployment parameters for an install

     Returns the values AWS Marketplace stores in the buyer's deployment parameter secret, including a
    phone home token for the install's latest stack version. Calling it again returns the same token
    while it is valid.

    Args:
        install_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    install_id: str,
    *,
    client: AuthenticatedClient,
) -> ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse | None:
    """create the AWS Marketplace deployment parameters for an install

     Returns the values AWS Marketplace stores in the buyer's deployment parameter secret, including a
    phone home token for the install's latest stack version. Calling it again returns the same token
    while it is valid.

    Args:
        install_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse
    """

    return sync_detailed(
        install_id=install_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    install_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse]:
    """create the AWS Marketplace deployment parameters for an install

     Returns the values AWS Marketplace stores in the buyer's deployment parameter secret, including a
    phone home token for the install's latest stack version. Calling it again returns the same token
    while it is valid.

    Args:
        install_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    install_id: str,
    *,
    client: AuthenticatedClient,
) -> ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse | None:
    """create the AWS Marketplace deployment parameters for an install

     Returns the values AWS Marketplace stores in the buyer's deployment parameter secret, including a
    phone home token for the install's latest stack version. Calling it again returns the same token
    while it is valid.

    Args:
        install_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAWSMarketplaceDeploymentParameters | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            install_id=install_id,
            client=client,
        )
    ).parsed
