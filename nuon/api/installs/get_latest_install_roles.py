from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_install_roles import AppInstallRoles
from ...models.get_latest_install_roles_config_source import GetLatestInstallRolesConfigSource
from ...models.stderr_err_response import StderrErrResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    install_id: str,
    *,
    config_source: GetLatestInstallRolesConfigSource | Unset = GetLatestInstallRolesConfigSource.ACTIVE,
    offset: int | Unset = 0,
    limit: int | Unset = 10,
    page: int | Unset = 0,
    q: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_config_source: str | Unset = UNSET
    if not isinstance(config_source, Unset):
        json_config_source = config_source.value

    params["config_source"] = json_config_source

    params["offset"] = offset

    params["limit"] = limit

    params["page"] = page

    params["q"] = q

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/installs/{install_id}/roles/latest".format(
            install_id=quote(str(install_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> StderrErrResponse | list[AppInstallRoles] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = AppInstallRoles.from_dict(response_200_item_data)

            response_200.append(response_200_item)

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
) -> Response[StderrErrResponse | list[AppInstallRoles]]:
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
    config_source: GetLatestInstallRolesConfigSource | Unset = GetLatestInstallRolesConfigSource.ACTIVE,
    offset: int | Unset = 0,
    limit: int | Unset = 10,
    page: int | Unset = 0,
    q: str | Unset = UNSET,
) -> Response[StderrErrResponse | list[AppInstallRoles]]:
    """get latest install roles

     get install roles for the active app config, or for the app config the last applied stack version
    was applied with

    Args:
        install_id (str):
        config_source (GetLatestInstallRolesConfigSource | Unset):  Default:
            GetLatestInstallRolesConfigSource.ACTIVE.
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 10.
        page (int | Unset):  Default: 0.
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StderrErrResponse | list[AppInstallRoles]]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        config_source=config_source,
        offset=offset,
        limit=limit,
        page=page,
        q=q,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    install_id: str,
    *,
    client: AuthenticatedClient,
    config_source: GetLatestInstallRolesConfigSource | Unset = GetLatestInstallRolesConfigSource.ACTIVE,
    offset: int | Unset = 0,
    limit: int | Unset = 10,
    page: int | Unset = 0,
    q: str | Unset = UNSET,
) -> StderrErrResponse | list[AppInstallRoles] | None:
    """get latest install roles

     get install roles for the active app config, or for the app config the last applied stack version
    was applied with

    Args:
        install_id (str):
        config_source (GetLatestInstallRolesConfigSource | Unset):  Default:
            GetLatestInstallRolesConfigSource.ACTIVE.
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 10.
        page (int | Unset):  Default: 0.
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StderrErrResponse | list[AppInstallRoles]
    """

    return sync_detailed(
        install_id=install_id,
        client=client,
        config_source=config_source,
        offset=offset,
        limit=limit,
        page=page,
        q=q,
    ).parsed


async def asyncio_detailed(
    install_id: str,
    *,
    client: AuthenticatedClient,
    config_source: GetLatestInstallRolesConfigSource | Unset = GetLatestInstallRolesConfigSource.ACTIVE,
    offset: int | Unset = 0,
    limit: int | Unset = 10,
    page: int | Unset = 0,
    q: str | Unset = UNSET,
) -> Response[StderrErrResponse | list[AppInstallRoles]]:
    """get latest install roles

     get install roles for the active app config, or for the app config the last applied stack version
    was applied with

    Args:
        install_id (str):
        config_source (GetLatestInstallRolesConfigSource | Unset):  Default:
            GetLatestInstallRolesConfigSource.ACTIVE.
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 10.
        page (int | Unset):  Default: 0.
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StderrErrResponse | list[AppInstallRoles]]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        config_source=config_source,
        offset=offset,
        limit=limit,
        page=page,
        q=q,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    install_id: str,
    *,
    client: AuthenticatedClient,
    config_source: GetLatestInstallRolesConfigSource | Unset = GetLatestInstallRolesConfigSource.ACTIVE,
    offset: int | Unset = 0,
    limit: int | Unset = 10,
    page: int | Unset = 0,
    q: str | Unset = UNSET,
) -> StderrErrResponse | list[AppInstallRoles] | None:
    """get latest install roles

     get install roles for the active app config, or for the app config the last applied stack version
    was applied with

    Args:
        install_id (str):
        config_source (GetLatestInstallRolesConfigSource | Unset):  Default:
            GetLatestInstallRolesConfigSource.ACTIVE.
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 10.
        page (int | Unset):  Default: 0.
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StderrErrResponse | list[AppInstallRoles]
    """

    return (
        await asyncio_detailed(
            install_id=install_id,
            client=client,
            config_source=config_source,
            offset=offset,
            limit=limit,
            page=page,
            q=q,
        )
    ).parsed
