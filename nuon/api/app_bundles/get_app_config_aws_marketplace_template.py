from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_app_config_aws_marketplace_template_response_200 import GetAppConfigAwsMarketplaceTemplateResponse200
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    app_id: str,
    config_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/apps/{app_id}/configs/{config_id}/aws-marketplace-template".format(
            app_id=quote(str(app_id), safe=""),
            config_id=quote(str(config_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = GetAppConfigAwsMarketplaceTemplateResponse200.from_dict(response.json())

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
) -> Response[GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    config_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse]:
    """get the AWS Marketplace install stack template for an app config

     Renders one static CloudFormation template for every install of this app config. Install identity is
    read at deploy time from the Secrets Manager secret passed as NuonInstallSecretArn.

    Args:
        app_id (str):
        config_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        config_id=config_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    config_id: str,
    *,
    client: AuthenticatedClient,
) -> GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse | None:
    """get the AWS Marketplace install stack template for an app config

     Renders one static CloudFormation template for every install of this app config. Install identity is
    read at deploy time from the Secrets Manager secret passed as NuonInstallSecretArn.

    Args:
        app_id (str):
        config_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse
    """

    return sync_detailed(
        app_id=app_id,
        config_id=config_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    config_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse]:
    """get the AWS Marketplace install stack template for an app config

     Renders one static CloudFormation template for every install of this app config. Install identity is
    read at deploy time from the Secrets Manager secret passed as NuonInstallSecretArn.

    Args:
        app_id (str):
        config_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        config_id=config_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    config_id: str,
    *,
    client: AuthenticatedClient,
) -> GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse | None:
    """get the AWS Marketplace install stack template for an app config

     Renders one static CloudFormation template for every install of this app config. Install identity is
    read at deploy time from the Secrets Manager secret passed as NuonInstallSecretArn.

    Args:
        app_id (str):
        config_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetAppConfigAwsMarketplaceTemplateResponse200 | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            config_id=config_id,
            client=client,
        )
    ).parsed
