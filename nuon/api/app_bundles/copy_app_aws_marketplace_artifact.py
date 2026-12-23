from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_aws_marketplace_artifact_copy import ServiceAWSMarketplaceArtifactCopy
from ...models.stderr_err_response import StderrErrResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: str,
    build_id: str,
    *,
    dry_run: bool | Unset = False,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["dry_run"] = dry_run

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/apps/{app_id}/aws-marketplace/artifacts/{build_id}".format(
            app_id=quote(str(app_id), safe=""),
            build_id=quote(str(build_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceAWSMarketplaceArtifactCopy | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = ServiceAWSMarketplaceArtifactCopy.from_dict(response.json())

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
) -> Response[ServiceAWSMarketplaceArtifactCopy | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    build_id: str,
    *,
    client: AuthenticatedClient,
    dry_run: bool | Unset = False,
) -> Response[ServiceAWSMarketplaceArtifactCopy | StderrErrResponse]:
    """Copy a build artifact into the app's AWS Marketplace container product

     Copies a Terraform, Helm, Kubernetes manifest or Pulumi build of the current Marketplace app config
    from Nuon's registry into the add-on's repository for that component, by digest and tagged with the
    build ID, using the seller cloud connection. `nuon marketplace release --app-images` calls this for
    every artifact target before it creates the version.

    Args:
        app_id (str):
        build_id (str):
        dry_run (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAWSMarketplaceArtifactCopy | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        build_id=build_id,
        dry_run=dry_run,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    build_id: str,
    *,
    client: AuthenticatedClient,
    dry_run: bool | Unset = False,
) -> ServiceAWSMarketplaceArtifactCopy | StderrErrResponse | None:
    """Copy a build artifact into the app's AWS Marketplace container product

     Copies a Terraform, Helm, Kubernetes manifest or Pulumi build of the current Marketplace app config
    from Nuon's registry into the add-on's repository for that component, by digest and tagged with the
    build ID, using the seller cloud connection. `nuon marketplace release --app-images` calls this for
    every artifact target before it creates the version.

    Args:
        app_id (str):
        build_id (str):
        dry_run (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAWSMarketplaceArtifactCopy | StderrErrResponse
    """

    return sync_detailed(
        app_id=app_id,
        build_id=build_id,
        client=client,
        dry_run=dry_run,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    build_id: str,
    *,
    client: AuthenticatedClient,
    dry_run: bool | Unset = False,
) -> Response[ServiceAWSMarketplaceArtifactCopy | StderrErrResponse]:
    """Copy a build artifact into the app's AWS Marketplace container product

     Copies a Terraform, Helm, Kubernetes manifest or Pulumi build of the current Marketplace app config
    from Nuon's registry into the add-on's repository for that component, by digest and tagged with the
    build ID, using the seller cloud connection. `nuon marketplace release --app-images` calls this for
    every artifact target before it creates the version.

    Args:
        app_id (str):
        build_id (str):
        dry_run (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAWSMarketplaceArtifactCopy | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        build_id=build_id,
        dry_run=dry_run,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    build_id: str,
    *,
    client: AuthenticatedClient,
    dry_run: bool | Unset = False,
) -> ServiceAWSMarketplaceArtifactCopy | StderrErrResponse | None:
    """Copy a build artifact into the app's AWS Marketplace container product

     Copies a Terraform, Helm, Kubernetes manifest or Pulumi build of the current Marketplace app config
    from Nuon's registry into the add-on's repository for that component, by digest and tagged with the
    build ID, using the seller cloud connection. `nuon marketplace release --app-images` calls this for
    every artifact target before it creates the version.

    Args:
        app_id (str):
        build_id (str):
        dry_run (bool | Unset):  Default: False.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAWSMarketplaceArtifactCopy | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            build_id=build_id,
            client=client,
            dry_run=dry_run,
        )
    ).parsed
