from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_app_fleet_install import ServiceAppFleetInstall
from ...models.stderr_err_response import StderrErrResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: str,
    *,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    applied_run_id: str | Unset = UNSET,
    exclude_applied_run_id: str | Unset = UNSET,
    app_branch_id: str | Unset = UNSET,
    app_branch_group: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    page: int | Unset = 0,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["q"] = q

    params["labels"] = labels

    params["health"] = health

    params["runner_status"] = runner_status

    params["rollout"] = rollout

    params["component_id"] = component_id

    params["resource_type"] = resource_type

    params["applied_run_id"] = applied_run_id

    params["exclude_applied_run_id"] = exclude_applied_run_id

    params["app_branch_id"] = app_branch_id

    params["app_branch_group"] = app_branch_group

    params["offset"] = offset

    params["limit"] = limit

    params["page"] = page

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/apps/{app_id}/fleet/installs".format(
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> StderrErrResponse | list[ServiceAppFleetInstall] | None:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = ServiceAppFleetInstall.from_dict(response_200_item_data)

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
) -> Response[StderrErrResponse | list[ServiceAppFleetInstall]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    applied_run_id: str | Unset = UNSET,
    exclude_applied_run_id: str | Unset = UNSET,
    app_branch_id: str | Unset = UNSET,
    app_branch_group: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    page: int | Unset = 0,
) -> Response[StderrErrResponse | list[ServiceAppFleetInstall]]:
    """paginated installs for an app fleet

     Returns the app's installs matching the fleet filters, ordered by rollout, health severity, then
    name. Pass app_branch_id and app_branch_group to page through one install group, for example when a
    lane card's panel is opened.

    Args:
        app_id (str):
        q (str | Unset):
        labels (str | Unset):
        health (str | Unset):
        runner_status (str | Unset):
        rollout (str | Unset):
        component_id (str | Unset):
        resource_type (str | Unset):
        applied_run_id (str | Unset):
        exclude_applied_run_id (str | Unset):
        app_branch_id (str | Unset):
        app_branch_group (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.
        page (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StderrErrResponse | list[ServiceAppFleetInstall]]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        q=q,
        labels=labels,
        health=health,
        runner_status=runner_status,
        rollout=rollout,
        component_id=component_id,
        resource_type=resource_type,
        applied_run_id=applied_run_id,
        exclude_applied_run_id=exclude_applied_run_id,
        app_branch_id=app_branch_id,
        app_branch_group=app_branch_group,
        offset=offset,
        limit=limit,
        page=page,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    applied_run_id: str | Unset = UNSET,
    exclude_applied_run_id: str | Unset = UNSET,
    app_branch_id: str | Unset = UNSET,
    app_branch_group: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    page: int | Unset = 0,
) -> StderrErrResponse | list[ServiceAppFleetInstall] | None:
    """paginated installs for an app fleet

     Returns the app's installs matching the fleet filters, ordered by rollout, health severity, then
    name. Pass app_branch_id and app_branch_group to page through one install group, for example when a
    lane card's panel is opened.

    Args:
        app_id (str):
        q (str | Unset):
        labels (str | Unset):
        health (str | Unset):
        runner_status (str | Unset):
        rollout (str | Unset):
        component_id (str | Unset):
        resource_type (str | Unset):
        applied_run_id (str | Unset):
        exclude_applied_run_id (str | Unset):
        app_branch_id (str | Unset):
        app_branch_group (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.
        page (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StderrErrResponse | list[ServiceAppFleetInstall]
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        q=q,
        labels=labels,
        health=health,
        runner_status=runner_status,
        rollout=rollout,
        component_id=component_id,
        resource_type=resource_type,
        applied_run_id=applied_run_id,
        exclude_applied_run_id=exclude_applied_run_id,
        app_branch_id=app_branch_id,
        app_branch_group=app_branch_group,
        offset=offset,
        limit=limit,
        page=page,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    applied_run_id: str | Unset = UNSET,
    exclude_applied_run_id: str | Unset = UNSET,
    app_branch_id: str | Unset = UNSET,
    app_branch_group: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    page: int | Unset = 0,
) -> Response[StderrErrResponse | list[ServiceAppFleetInstall]]:
    """paginated installs for an app fleet

     Returns the app's installs matching the fleet filters, ordered by rollout, health severity, then
    name. Pass app_branch_id and app_branch_group to page through one install group, for example when a
    lane card's panel is opened.

    Args:
        app_id (str):
        q (str | Unset):
        labels (str | Unset):
        health (str | Unset):
        runner_status (str | Unset):
        rollout (str | Unset):
        component_id (str | Unset):
        resource_type (str | Unset):
        applied_run_id (str | Unset):
        exclude_applied_run_id (str | Unset):
        app_branch_id (str | Unset):
        app_branch_group (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.
        page (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[StderrErrResponse | list[ServiceAppFleetInstall]]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        q=q,
        labels=labels,
        health=health,
        runner_status=runner_status,
        rollout=rollout,
        component_id=component_id,
        resource_type=resource_type,
        applied_run_id=applied_run_id,
        exclude_applied_run_id=exclude_applied_run_id,
        app_branch_id=app_branch_id,
        app_branch_group=app_branch_group,
        offset=offset,
        limit=limit,
        page=page,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    *,
    client: AuthenticatedClient,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    resource_type: str | Unset = UNSET,
    applied_run_id: str | Unset = UNSET,
    exclude_applied_run_id: str | Unset = UNSET,
    app_branch_id: str | Unset = UNSET,
    app_branch_group: str | Unset = UNSET,
    offset: int | Unset = 0,
    limit: int | Unset = 50,
    page: int | Unset = 0,
) -> StderrErrResponse | list[ServiceAppFleetInstall] | None:
    """paginated installs for an app fleet

     Returns the app's installs matching the fleet filters, ordered by rollout, health severity, then
    name. Pass app_branch_id and app_branch_group to page through one install group, for example when a
    lane card's panel is opened.

    Args:
        app_id (str):
        q (str | Unset):
        labels (str | Unset):
        health (str | Unset):
        runner_status (str | Unset):
        rollout (str | Unset):
        component_id (str | Unset):
        resource_type (str | Unset):
        applied_run_id (str | Unset):
        exclude_applied_run_id (str | Unset):
        app_branch_id (str | Unset):
        app_branch_group (str | Unset):
        offset (int | Unset):  Default: 0.
        limit (int | Unset):  Default: 50.
        page (int | Unset):  Default: 0.

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        StderrErrResponse | list[ServiceAppFleetInstall]
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            q=q,
            labels=labels,
            health=health,
            runner_status=runner_status,
            rollout=rollout,
            component_id=component_id,
            resource_type=resource_type,
            applied_run_id=applied_run_id,
            exclude_applied_run_id=exclude_applied_run_id,
            app_branch_id=app_branch_id,
            app_branch_group=app_branch_group,
            offset=offset,
            limit=limit,
            page=page,
        )
    ).parsed
