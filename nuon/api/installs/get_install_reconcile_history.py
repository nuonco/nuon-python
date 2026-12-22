from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_reconcile_history import ServiceReconcileHistory
from ...models.stderr_err_response import StderrErrResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    install_id: str,
    *,
    resource_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["resource_id"] = resource_id

    params["before"] = before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/installs/{install_id}/reconcile/cycles".format(
            install_id=quote(str(install_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceReconcileHistory | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = ServiceReconcileHistory.from_dict(response.json())

        return response_200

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
) -> Response[ServiceReconcileHistory | StderrErrResponse]:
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
    resource_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
) -> Response[ServiceReconcileHistory | StderrErrResponse]:
    """List reconcile cycle summaries, newest first

    Args:
        install_id (str):
        resource_id (str | Unset):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceReconcileHistory | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        resource_id=resource_id,
        before=before,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    install_id: str,
    *,
    client: AuthenticatedClient,
    resource_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
) -> ServiceReconcileHistory | StderrErrResponse | None:
    """List reconcile cycle summaries, newest first

    Args:
        install_id (str):
        resource_id (str | Unset):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceReconcileHistory | StderrErrResponse
    """

    return sync_detailed(
        install_id=install_id,
        client=client,
        resource_id=resource_id,
        before=before,
    ).parsed


async def asyncio_detailed(
    install_id: str,
    *,
    client: AuthenticatedClient,
    resource_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
) -> Response[ServiceReconcileHistory | StderrErrResponse]:
    """List reconcile cycle summaries, newest first

    Args:
        install_id (str):
        resource_id (str | Unset):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceReconcileHistory | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        resource_id=resource_id,
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    install_id: str,
    *,
    client: AuthenticatedClient,
    resource_id: str | Unset = UNSET,
    before: str | Unset = UNSET,
) -> ServiceReconcileHistory | StderrErrResponse | None:
    """List reconcile cycle summaries, newest first

    Args:
        install_id (str):
        resource_id (str | Unset):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceReconcileHistory | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            install_id=install_id,
            client=client,
            resource_id=resource_id,
            before=before,
        )
    ).parsed
