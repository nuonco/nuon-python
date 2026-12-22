from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_reconcile_cycle_response import ServiceReconcileCycleResponse
from ...models.service_restart_install_reconcile_cycle_request import ServiceRestartInstallReconcileCycleRequest
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    install_id: str,
    cycle_id: str,
    *,
    body: ServiceRestartInstallReconcileCycleRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/installs/{install_id}/reconcile/cycles/{cycle_id}/restart".format(
            install_id=quote(str(install_id), safe=""),
            cycle_id=quote(str(cycle_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceReconcileCycleResponse | StderrErrResponse | None:
    if response.status_code == 202:
        response_202 = ServiceReconcileCycleResponse.from_dict(response.json())

        return response_202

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
) -> Response[ServiceReconcileCycleResponse | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    install_id: str,
    cycle_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceRestartInstallReconcileCycleRequest,
) -> Response[ServiceReconcileCycleResponse | StderrErrResponse]:
    """Stop gracefully and start a new cycle on the latest target. Returns the stopping cycle and workflow
    IDs.

    Args:
        install_id (str):
        cycle_id (str):
        body (ServiceRestartInstallReconcileCycleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceReconcileCycleResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        cycle_id=cycle_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    install_id: str,
    cycle_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceRestartInstallReconcileCycleRequest,
) -> ServiceReconcileCycleResponse | StderrErrResponse | None:
    """Stop gracefully and start a new cycle on the latest target. Returns the stopping cycle and workflow
    IDs.

    Args:
        install_id (str):
        cycle_id (str):
        body (ServiceRestartInstallReconcileCycleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceReconcileCycleResponse | StderrErrResponse
    """

    return sync_detailed(
        install_id=install_id,
        cycle_id=cycle_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    install_id: str,
    cycle_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceRestartInstallReconcileCycleRequest,
) -> Response[ServiceReconcileCycleResponse | StderrErrResponse]:
    """Stop gracefully and start a new cycle on the latest target. Returns the stopping cycle and workflow
    IDs.

    Args:
        install_id (str):
        cycle_id (str):
        body (ServiceRestartInstallReconcileCycleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceReconcileCycleResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        cycle_id=cycle_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    install_id: str,
    cycle_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceRestartInstallReconcileCycleRequest,
) -> ServiceReconcileCycleResponse | StderrErrResponse | None:
    """Stop gracefully and start a new cycle on the latest target. Returns the stopping cycle and workflow
    IDs.

    Args:
        install_id (str):
        cycle_id (str):
        body (ServiceRestartInstallReconcileCycleRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceReconcileCycleResponse | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            install_id=install_id,
            cycle_id=cycle_id,
            client=client,
            body=body,
        )
    ).parsed
