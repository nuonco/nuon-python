from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_app_aws_marketplace_template_revision import AppAppAWSMarketplaceTemplateRevision
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    app_id: str,
    revision_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/apps/{app_id}/aws-marketplace/template-revisions/{revision_id}/retire".format(
            app_id=quote(str(app_id), safe=""),
            revision_id=quote(str(revision_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppAppAWSMarketplaceTemplateRevision | StderrErrResponse | None:
    if response.status_code == 202:
        response_202 = AppAppAWSMarketplaceTemplateRevision.from_dict(response.json())

        return response_202

    if response.status_code == 400:
        response_400 = StderrErrResponse.from_dict(response.json())

        return response_400

    if response.status_code == 404:
        response_404 = StderrErrResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = StderrErrResponse.from_dict(response.json())

        return response_409

    if response.status_code == 500:
        response_500 = StderrErrResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AppAppAWSMarketplaceTemplateRevision | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    revision_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[AppAppAWSMarketplaceTemplateRevision | StderrErrResponse]:
    """retire an AWS Marketplace Quick Launch template revision

     Removes a template from the app's Quick Launch delivery option through an AWS Marketplace change
    set. Buyers can no longer launch or update stacks from it. The newest revision cannot be retired.

    Args:
        app_id (str):
        revision_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppAppAWSMarketplaceTemplateRevision | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        revision_id=revision_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    revision_id: str,
    *,
    client: AuthenticatedClient,
) -> AppAppAWSMarketplaceTemplateRevision | StderrErrResponse | None:
    """retire an AWS Marketplace Quick Launch template revision

     Removes a template from the app's Quick Launch delivery option through an AWS Marketplace change
    set. Buyers can no longer launch or update stacks from it. The newest revision cannot be retired.

    Args:
        app_id (str):
        revision_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppAppAWSMarketplaceTemplateRevision | StderrErrResponse
    """

    return sync_detailed(
        app_id=app_id,
        revision_id=revision_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    revision_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[AppAppAWSMarketplaceTemplateRevision | StderrErrResponse]:
    """retire an AWS Marketplace Quick Launch template revision

     Removes a template from the app's Quick Launch delivery option through an AWS Marketplace change
    set. Buyers can no longer launch or update stacks from it. The newest revision cannot be retired.

    Args:
        app_id (str):
        revision_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppAppAWSMarketplaceTemplateRevision | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        revision_id=revision_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    revision_id: str,
    *,
    client: AuthenticatedClient,
) -> AppAppAWSMarketplaceTemplateRevision | StderrErrResponse | None:
    """retire an AWS Marketplace Quick Launch template revision

     Removes a template from the app's Quick Launch delivery option through an AWS Marketplace change
    set. Buyers can no longer launch or update stacks from it. The newest revision cannot be retired.

    Args:
        app_id (str):
        revision_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppAppAWSMarketplaceTemplateRevision | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            revision_id=revision_id,
            client=client,
        )
    ).parsed
