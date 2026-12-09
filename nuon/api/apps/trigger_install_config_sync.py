from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_trigger_install_config_sync_request import ServiceTriggerInstallConfigSyncRequest
from ...models.stderr_err_response import StderrErrResponse
from ...models.trigger_install_config_sync_response_202 import TriggerInstallConfigSyncResponse202
from ...types import Response


def _get_kwargs(
    app_id: str,
    app_branch_id: str,
    *,
    body: ServiceTriggerInstallConfigSyncRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/apps/{app_id}/branches/{app_branch_id}/sync-install-configs".format(
            app_id=quote(str(app_id), safe=""),
            app_branch_id=quote(str(app_branch_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> StderrErrResponse | TriggerInstallConfigSyncResponse202 | None:
    if response.status_code == 202:
        response_202 = TriggerInstallConfigSyncResponse202.from_dict(response.json())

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

    if response.status_code == 500:
        response_500 = StderrErrResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[StderrErrResponse | TriggerInstallConfigSyncResponse202]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    app_branch_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceTriggerInstallConfigSyncRequest,
) -> Response[StderrErrResponse | TriggerInstallConfigSyncResponse202]:
    """trigger install config sync from git

     Triggers a sync of install configs from the installs.toml VCS repo configured in the app config for
    installs on this app branch. Optionally specify install_name to sync a single install on the branch.

    Args:
        app_id (str):
        app_branch_id (str):
        body (ServiceTriggerInstallConfigSyncRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StderrErrResponse | TriggerInstallConfigSyncResponse202]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        app_branch_id=app_branch_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    app_branch_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceTriggerInstallConfigSyncRequest,
) -> StderrErrResponse | TriggerInstallConfigSyncResponse202 | None:
    """trigger install config sync from git

     Triggers a sync of install configs from the installs.toml VCS repo configured in the app config for
    installs on this app branch. Optionally specify install_name to sync a single install on the branch.

    Args:
        app_id (str):
        app_branch_id (str):
        body (ServiceTriggerInstallConfigSyncRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StderrErrResponse | TriggerInstallConfigSyncResponse202
    """

    return sync_detailed(
        app_id=app_id,
        app_branch_id=app_branch_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    app_branch_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceTriggerInstallConfigSyncRequest,
) -> Response[StderrErrResponse | TriggerInstallConfigSyncResponse202]:
    """trigger install config sync from git

     Triggers a sync of install configs from the installs.toml VCS repo configured in the app config for
    installs on this app branch. Optionally specify install_name to sync a single install on the branch.

    Args:
        app_id (str):
        app_branch_id (str):
        body (ServiceTriggerInstallConfigSyncRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StderrErrResponse | TriggerInstallConfigSyncResponse202]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        app_branch_id=app_branch_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    app_branch_id: str,
    *,
    client: AuthenticatedClient,
    body: ServiceTriggerInstallConfigSyncRequest,
) -> StderrErrResponse | TriggerInstallConfigSyncResponse202 | None:
    """trigger install config sync from git

     Triggers a sync of install configs from the installs.toml VCS repo configured in the app config for
    installs on this app branch. Optionally specify install_name to sync a single install on the branch.

    Args:
        app_id (str):
        app_branch_id (str):
        body (ServiceTriggerInstallConfigSyncRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StderrErrResponse | TriggerInstallConfigSyncResponse202
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            app_branch_id=app_branch_id,
            client=client,
            body=body,
        )
    ).parsed
