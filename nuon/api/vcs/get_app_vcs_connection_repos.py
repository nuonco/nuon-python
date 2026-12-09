from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_app_vcs_connection_repos_response import ServiceAppVCSConnectionReposResponse
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    app_id: str,
    connection_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/apps/{app_id}/vcs-connections/{connection_id}/repos".format(
            app_id=quote(str(app_id), safe=""),
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceAppVCSConnectionReposResponse | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = ServiceAppVCSConnectionReposResponse.from_dict(response.json())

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
) -> Response[ServiceAppVCSConnectionReposResponse | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    connection_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ServiceAppVCSConnectionReposResponse | StderrErrResponse]:
    """list repositories an app can use from a vcs connection

     Lists repositories of an org VCS connection for configuring this app's sources.

    Args:
        app_id (str):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAppVCSConnectionReposResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        connection_id=connection_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    connection_id: str,
    *,
    client: AuthenticatedClient,
) -> ServiceAppVCSConnectionReposResponse | StderrErrResponse | None:
    """list repositories an app can use from a vcs connection

     Lists repositories of an org VCS connection for configuring this app's sources.

    Args:
        app_id (str):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAppVCSConnectionReposResponse | StderrErrResponse
    """

    return sync_detailed(
        app_id=app_id,
        connection_id=connection_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    connection_id: str,
    *,
    client: AuthenticatedClient,
) -> Response[ServiceAppVCSConnectionReposResponse | StderrErrResponse]:
    """list repositories an app can use from a vcs connection

     Lists repositories of an org VCS connection for configuring this app's sources.

    Args:
        app_id (str):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAppVCSConnectionReposResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        connection_id=connection_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    connection_id: str,
    *,
    client: AuthenticatedClient,
) -> ServiceAppVCSConnectionReposResponse | StderrErrResponse | None:
    """list repositories an app can use from a vcs connection

     Lists repositories of an org VCS connection for configuring this app's sources.

    Args:
        app_id (str):
        connection_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAppVCSConnectionReposResponse | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            connection_id=connection_id,
            client=client,
        )
    ).parsed
