from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_install_overview_response import ServiceInstallOverviewResponse
from ...models.stderr_err_response import StderrErrResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    install_id: str,
    *,
    include_resource_sync_status: bool | Unset = True,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["include_resource_sync_status"] = include_resource_sync_status

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/installs/{install_id}/overview".format(
            install_id=quote(str(install_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceInstallOverviewResponse | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = ServiceInstallOverviewResponse.from_dict(response.json())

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
) -> Response[ServiceInstallOverviewResponse | StderrErrResponse]:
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
    include_resource_sync_status: bool | Unset = True,
) -> Response[ServiceInstallOverviewResponse | StderrErrResponse]:
    """install overview

     Returns branch tracking, config drift, and per-resource sync status for an install. The desired app
    branch run (desired_run) is the run that produced the install's selected app_config_id, and the
    applied app branch run (applied_run) is the run that produced the app config it last applied.
    runs_behind counts successful runs after the applied app branch run, up to and including the desired
    app branch run, excluding previews, no-config-change runs, and runs that reproduce the applied
    configuration. It is omitted when the desired app config has no recorded app branch run.
    successful_runs includes the newest 50 runs behind with their associated commits, ordered by run
    creation time. applied_commit, selected_commit, expected_commit, commits_behind, and pending_commits
    are deprecated aliases of applied_run, desired_run, desired_run, runs_behind, and successful_runs.
    config_drift compares applied app config IDs for compatibility. resource_sync_status compares
    resources against the selected app config's builds and relevant inputs, separating changes not
    applied from state drift detected by scans.

    Args:
        install_id (str):
        include_resource_sync_status (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceInstallOverviewResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        include_resource_sync_status=include_resource_sync_status,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    install_id: str,
    *,
    client: AuthenticatedClient,
    include_resource_sync_status: bool | Unset = True,
) -> ServiceInstallOverviewResponse | StderrErrResponse | None:
    """install overview

     Returns branch tracking, config drift, and per-resource sync status for an install. The desired app
    branch run (desired_run) is the run that produced the install's selected app_config_id, and the
    applied app branch run (applied_run) is the run that produced the app config it last applied.
    runs_behind counts successful runs after the applied app branch run, up to and including the desired
    app branch run, excluding previews, no-config-change runs, and runs that reproduce the applied
    configuration. It is omitted when the desired app config has no recorded app branch run.
    successful_runs includes the newest 50 runs behind with their associated commits, ordered by run
    creation time. applied_commit, selected_commit, expected_commit, commits_behind, and pending_commits
    are deprecated aliases of applied_run, desired_run, desired_run, runs_behind, and successful_runs.
    config_drift compares applied app config IDs for compatibility. resource_sync_status compares
    resources against the selected app config's builds and relevant inputs, separating changes not
    applied from state drift detected by scans.

    Args:
        install_id (str):
        include_resource_sync_status (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceInstallOverviewResponse | StderrErrResponse
    """

    return sync_detailed(
        install_id=install_id,
        client=client,
        include_resource_sync_status=include_resource_sync_status,
    ).parsed


async def asyncio_detailed(
    install_id: str,
    *,
    client: AuthenticatedClient,
    include_resource_sync_status: bool | Unset = True,
) -> Response[ServiceInstallOverviewResponse | StderrErrResponse]:
    """install overview

     Returns branch tracking, config drift, and per-resource sync status for an install. The desired app
    branch run (desired_run) is the run that produced the install's selected app_config_id, and the
    applied app branch run (applied_run) is the run that produced the app config it last applied.
    runs_behind counts successful runs after the applied app branch run, up to and including the desired
    app branch run, excluding previews, no-config-change runs, and runs that reproduce the applied
    configuration. It is omitted when the desired app config has no recorded app branch run.
    successful_runs includes the newest 50 runs behind with their associated commits, ordered by run
    creation time. applied_commit, selected_commit, expected_commit, commits_behind, and pending_commits
    are deprecated aliases of applied_run, desired_run, desired_run, runs_behind, and successful_runs.
    config_drift compares applied app config IDs for compatibility. resource_sync_status compares
    resources against the selected app config's builds and relevant inputs, separating changes not
    applied from state drift detected by scans.

    Args:
        install_id (str):
        include_resource_sync_status (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceInstallOverviewResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        include_resource_sync_status=include_resource_sync_status,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    install_id: str,
    *,
    client: AuthenticatedClient,
    include_resource_sync_status: bool | Unset = True,
) -> ServiceInstallOverviewResponse | StderrErrResponse | None:
    """install overview

     Returns branch tracking, config drift, and per-resource sync status for an install. The desired app
    branch run (desired_run) is the run that produced the install's selected app_config_id, and the
    applied app branch run (applied_run) is the run that produced the app config it last applied.
    runs_behind counts successful runs after the applied app branch run, up to and including the desired
    app branch run, excluding previews, no-config-change runs, and runs that reproduce the applied
    configuration. It is omitted when the desired app config has no recorded app branch run.
    successful_runs includes the newest 50 runs behind with their associated commits, ordered by run
    creation time. applied_commit, selected_commit, expected_commit, commits_behind, and pending_commits
    are deprecated aliases of applied_run, desired_run, desired_run, runs_behind, and successful_runs.
    config_drift compares applied app config IDs for compatibility. resource_sync_status compares
    resources against the selected app config's builds and relevant inputs, separating changes not
    applied from state drift detected by scans.

    Args:
        install_id (str):
        include_resource_sync_status (bool | Unset):  Default: True.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceInstallOverviewResponse | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            install_id=install_id,
            client=client,
            include_resource_sync_status=include_resource_sync_status,
        )
    ).parsed
