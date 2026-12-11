from http import HTTPStatus
from typing import Any

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.app_org_invite import AppOrgInvite
from ...models.service_access_error_response import ServiceAccessErrorResponse
from ...models.service_create_org_invite_request import ServiceCreateOrgInviteRequest
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    *,
    body: ServiceCreateOrgInviteRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/orgs/current/invites",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse | None:
    if response.status_code == 201:
        response_201 = AppOrgInvite.from_dict(response.json())

        return response_201

    if response.status_code == 400:
        response_400 = ServiceAccessErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = StderrErrResponse.from_dict(response.json())

        return response_401

    if response.status_code == 403:
        response_403 = ServiceAccessErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ServiceAccessErrorResponse.from_dict(response.json())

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
) -> Response[AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient,
    body: ServiceCreateOrgInviteRequest,
) -> Response[AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse]:
    """Invite a user to the current org

     Invite a user (by email) to an org.

    This user will receive an email, and when they next log into the application will be added to the
    org.

    `role_type` is a legacy shorthand for `org_admin` or `org_read_only` across the whole org (the
    default is `org_admin`). It is stored as the matching org-scoped binding. This endpoint does not
    accept bindings; use `POST /v1/orgs/current/invites/scoped` to grant standard roles at org, app or
    install scope.

    Args:
        body (ServiceCreateOrgInviteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient,
    body: ServiceCreateOrgInviteRequest,
) -> AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse | None:
    """Invite a user to the current org

     Invite a user (by email) to an org.

    This user will receive an email, and when they next log into the application will be added to the
    org.

    `role_type` is a legacy shorthand for `org_admin` or `org_read_only` across the whole org (the
    default is `org_admin`). It is stored as the matching org-scoped binding. This endpoint does not
    accept bindings; use `POST /v1/orgs/current/invites/scoped` to grant standard roles at org, app or
    install scope.

    Args:
        body (ServiceCreateOrgInviteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient,
    body: ServiceCreateOrgInviteRequest,
) -> Response[AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse]:
    """Invite a user to the current org

     Invite a user (by email) to an org.

    This user will receive an email, and when they next log into the application will be added to the
    org.

    `role_type` is a legacy shorthand for `org_admin` or `org_read_only` across the whole org (the
    default is `org_admin`). It is stored as the matching org-scoped binding. This endpoint does not
    accept bindings; use `POST /v1/orgs/current/invites/scoped` to grant standard roles at org, app or
    install scope.

    Args:
        body (ServiceCreateOrgInviteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient,
    body: ServiceCreateOrgInviteRequest,
) -> AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse | None:
    """Invite a user to the current org

     Invite a user (by email) to an org.

    This user will receive an email, and when they next log into the application will be added to the
    org.

    `role_type` is a legacy shorthand for `org_admin` or `org_read_only` across the whole org (the
    default is `org_admin`). It is stored as the matching org-scoped binding. This endpoint does not
    accept bindings; use `POST /v1/orgs/current/invites/scoped` to grant standard roles at org, app or
    install scope.

    Args:
        body (ServiceCreateOrgInviteRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppOrgInvite | ServiceAccessErrorResponse | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
