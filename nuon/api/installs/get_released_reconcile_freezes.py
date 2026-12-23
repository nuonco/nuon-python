from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.stderr_err_response import StderrErrResponse
from ...models.syncstatus_freeze_history import SyncstatusFreezeHistory
from ...types import UNSET, Response, Unset


def _get_kwargs(
    install_id: str,
    *,
    before: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["before"] = before

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/installs/{install_id}/reconcile/freezes".format(
            install_id=quote(str(install_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> StderrErrResponse | SyncstatusFreezeHistory | None:
    if response.status_code == 200:
        response_200 = SyncstatusFreezeHistory.from_dict(response.json())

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
) -> Response[StderrErrResponse | SyncstatusFreezeHistory]:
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
    before: str | Unset = UNSET,
) -> Response[StderrErrResponse | SyncstatusFreezeHistory]:
    """List released freezes and their revisions, newest release first

    Args:
        install_id (str):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StderrErrResponse | SyncstatusFreezeHistory]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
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
    before: str | Unset = UNSET,
) -> StderrErrResponse | SyncstatusFreezeHistory | None:
    """List released freezes and their revisions, newest release first

    Args:
        install_id (str):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StderrErrResponse | SyncstatusFreezeHistory
    """

    return sync_detailed(
        install_id=install_id,
        client=client,
        before=before,
    ).parsed


async def asyncio_detailed(
    install_id: str,
    *,
    client: AuthenticatedClient,
    before: str | Unset = UNSET,
) -> Response[StderrErrResponse | SyncstatusFreezeHistory]:
    """List released freezes and their revisions, newest release first

    Args:
        install_id (str):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StderrErrResponse | SyncstatusFreezeHistory]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        before=before,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    install_id: str,
    *,
    client: AuthenticatedClient,
    before: str | Unset = UNSET,
) -> StderrErrResponse | SyncstatusFreezeHistory | None:
    """List released freezes and their revisions, newest release first

    Args:
        install_id (str):
        before (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StderrErrResponse | SyncstatusFreezeHistory
    """

    return (
        await asyncio_detailed(
            install_id=install_id,
            client=client,
            before=before,
        )
    ).parsed
