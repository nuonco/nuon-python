from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_install_reconcile import ServiceInstallReconcile
from ...models.service_set_install_reconcile_mode_request import ServiceSetInstallReconcileModeRequest
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    install_id: str,
    *,
    body: ServiceSetInstallReconcileModeRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/installs/{install_id}/reconcile".format(
            install_id=quote(str(install_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceInstallReconcile | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = ServiceInstallReconcile.from_dict(response.json())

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
) -> Response[ServiceInstallReconcile | StderrErrResponse]:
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
    body: ServiceSetInstallReconcileModeRequest,
) -> Response[ServiceInstallReconcile | StderrErrResponse]:
    """set the reconcile mode for an install

     Switches an install between off, manual, and continuous reconcile mode. Entering manual or
    continuous mode pauses ad-hoc deployments and deploy runbooks, gracefully cancelling any active ones
    when cancel_active_deployments is true. Requires the reconcile org feature.

    Args:
        install_id (str):
        body (ServiceSetInstallReconcileModeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceInstallReconcile | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    install_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceSetInstallReconcileModeRequest,
) -> ServiceInstallReconcile | StderrErrResponse | None:
    """set the reconcile mode for an install

     Switches an install between off, manual, and continuous reconcile mode. Entering manual or
    continuous mode pauses ad-hoc deployments and deploy runbooks, gracefully cancelling any active ones
    when cancel_active_deployments is true. Requires the reconcile org feature.

    Args:
        install_id (str):
        body (ServiceSetInstallReconcileModeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceInstallReconcile | StderrErrResponse
    """

    return sync_detailed(
        install_id=install_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    install_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceSetInstallReconcileModeRequest,
) -> Response[ServiceInstallReconcile | StderrErrResponse]:
    """set the reconcile mode for an install

     Switches an install between off, manual, and continuous reconcile mode. Entering manual or
    continuous mode pauses ad-hoc deployments and deploy runbooks, gracefully cancelling any active ones
    when cancel_active_deployments is true. Requires the reconcile org feature.

    Args:
        install_id (str):
        body (ServiceSetInstallReconcileModeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceInstallReconcile | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    install_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceSetInstallReconcileModeRequest,
) -> ServiceInstallReconcile | StderrErrResponse | None:
    """set the reconcile mode for an install

     Switches an install between off, manual, and continuous reconcile mode. Entering manual or
    continuous mode pauses ad-hoc deployments and deploy runbooks, gracefully cancelling any active ones
    when cancel_active_deployments is true. Requires the reconcile org feature.

    Args:
        install_id (str):
        body (ServiceSetInstallReconcileModeRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceInstallReconcile | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            install_id=install_id,
            client=client,
            body=body,
        )
    ).parsed
