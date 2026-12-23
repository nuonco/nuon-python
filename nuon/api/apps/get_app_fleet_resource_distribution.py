from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_app_fleet_resource_distribution import ServiceAppFleetResourceDistribution
from ...models.stderr_err_response import StderrErrResponse
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: str,
    *,
    app_branch_id: str,
    app_branch_group: str,
    resource_type: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["app_branch_id"] = app_branch_id

    params["app_branch_group"] = app_branch_group

    params["resource_type"] = resource_type

    params["component_id"] = component_id

    params["q"] = q

    params["labels"] = labels

    params["health"] = health

    params["runner_status"] = runner_status

    params["rollout"] = rollout

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/apps/{app_id}/fleet/resource-distribution".format(
            app_id=quote(str(app_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceAppFleetResourceDistribution | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = ServiceAppFleetResourceDistribution.from_dict(response.json())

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
) -> Response[ServiceAppFleetResourceDistribution | StderrErrResponse]:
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
    app_branch_id: str,
    app_branch_group: str,
    resource_type: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
) -> Response[ServiceAppFleetResourceDistribution | StderrErrResponse]:
    """Applied run distribution by resource in one install group

     Counts each resource once per matching install. Runs sharing an applied config share a bucket
    labeled by the newest tracking run. Returns the five largest buckets per resource, or all buckets
    when resource_type is set. Unknown means no applied config; unlinked means no matching tracked
    branch run.

    Args:
        app_id (str):
        app_branch_id (str):
        app_branch_group (str):
        resource_type (str | Unset):
        component_id (str | Unset):
        q (str | Unset):
        labels (str | Unset):
        health (str | Unset):
        runner_status (str | Unset):
        rollout (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAppFleetResourceDistribution | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        app_branch_id=app_branch_id,
        app_branch_group=app_branch_group,
        resource_type=resource_type,
        component_id=component_id,
        q=q,
        labels=labels,
        health=health,
        runner_status=runner_status,
        rollout=rollout,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    app_id: str,
    *,
    client: AuthenticatedClient,
    app_branch_id: str,
    app_branch_group: str,
    resource_type: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
) -> ServiceAppFleetResourceDistribution | StderrErrResponse | None:
    """Applied run distribution by resource in one install group

     Counts each resource once per matching install. Runs sharing an applied config share a bucket
    labeled by the newest tracking run. Returns the five largest buckets per resource, or all buckets
    when resource_type is set. Unknown means no applied config; unlinked means no matching tracked
    branch run.

    Args:
        app_id (str):
        app_branch_id (str):
        app_branch_group (str):
        resource_type (str | Unset):
        component_id (str | Unset):
        q (str | Unset):
        labels (str | Unset):
        health (str | Unset):
        runner_status (str | Unset):
        rollout (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAppFleetResourceDistribution | StderrErrResponse
    """

    return sync_detailed(
        app_id=app_id,
        client=client,
        app_branch_id=app_branch_id,
        app_branch_group=app_branch_group,
        resource_type=resource_type,
        component_id=component_id,
        q=q,
        labels=labels,
        health=health,
        runner_status=runner_status,
        rollout=rollout,
    ).parsed


async def asyncio_detailed(
    app_id: str,
    *,
    client: AuthenticatedClient,
    app_branch_id: str,
    app_branch_group: str,
    resource_type: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
) -> Response[ServiceAppFleetResourceDistribution | StderrErrResponse]:
    """Applied run distribution by resource in one install group

     Counts each resource once per matching install. Runs sharing an applied config share a bucket
    labeled by the newest tracking run. Returns the five largest buckets per resource, or all buckets
    when resource_type is set. Unknown means no applied config; unlinked means no matching tracked
    branch run.

    Args:
        app_id (str):
        app_branch_id (str):
        app_branch_group (str):
        resource_type (str | Unset):
        component_id (str | Unset):
        q (str | Unset):
        labels (str | Unset):
        health (str | Unset):
        runner_status (str | Unset):
        rollout (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceAppFleetResourceDistribution | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        app_branch_id=app_branch_id,
        app_branch_group=app_branch_group,
        resource_type=resource_type,
        component_id=component_id,
        q=q,
        labels=labels,
        health=health,
        runner_status=runner_status,
        rollout=rollout,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    app_id: str,
    *,
    client: AuthenticatedClient,
    app_branch_id: str,
    app_branch_group: str,
    resource_type: str | Unset = UNSET,
    component_id: str | Unset = UNSET,
    q: str | Unset = UNSET,
    labels: str | Unset = UNSET,
    health: str | Unset = UNSET,
    runner_status: str | Unset = UNSET,
    rollout: str | Unset = UNSET,
) -> ServiceAppFleetResourceDistribution | StderrErrResponse | None:
    """Applied run distribution by resource in one install group

     Counts each resource once per matching install. Runs sharing an applied config share a bucket
    labeled by the newest tracking run. Returns the five largest buckets per resource, or all buckets
    when resource_type is set. Unknown means no applied config; unlinked means no matching tracked
    branch run.

    Args:
        app_id (str):
        app_branch_id (str):
        app_branch_group (str):
        resource_type (str | Unset):
        component_id (str | Unset):
        q (str | Unset):
        labels (str | Unset):
        health (str | Unset):
        runner_status (str | Unset):
        rollout (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceAppFleetResourceDistribution | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            app_id=app_id,
            client=client,
            app_branch_id=app_branch_id,
            app_branch_group=app_branch_group,
            resource_type=resource_type,
            component_id=component_id,
            q=q,
            labels=labels,
            health=health,
            runner_status=runner_status,
            rollout=rollout,
        )
    ).parsed
