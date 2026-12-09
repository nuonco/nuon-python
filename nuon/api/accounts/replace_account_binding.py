from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account_binding_assignment import AccountBindingAssignment
from ...models.app_role_binding import AppRoleBinding
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    account_id: str,
    binding_id: str,
    *,
    body: AccountBindingAssignment,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "patch",
        "url": "/v1/accounts/{account_id}/bindings/{binding_id}".format(
            account_id=quote(str(account_id), safe=""),
            binding_id=quote(str(binding_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AppRoleBinding | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = AppRoleBinding.from_dict(response.json())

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
) -> Response[AppRoleBinding | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: str,
    binding_id: str,
    *,
    client: AuthenticatedClient,
    body: AccountBindingAssignment,
) -> Response[AppRoleBinding | StderrErrResponse]:
    """Replace an account binding in the current org

    Args:
        account_id (str):
        binding_id (str):
        body (AccountBindingAssignment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppRoleBinding | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        binding_id=binding_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    binding_id: str,
    *,
    client: AuthenticatedClient,
    body: AccountBindingAssignment,
) -> AppRoleBinding | StderrErrResponse | None:
    """Replace an account binding in the current org

    Args:
        account_id (str):
        binding_id (str):
        body (AccountBindingAssignment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppRoleBinding | StderrErrResponse
    """

    return sync_detailed(
        account_id=account_id,
        binding_id=binding_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    binding_id: str,
    *,
    client: AuthenticatedClient,
    body: AccountBindingAssignment,
) -> Response[AppRoleBinding | StderrErrResponse]:
    """Replace an account binding in the current org

    Args:
        account_id (str):
        binding_id (str):
        body (AccountBindingAssignment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AppRoleBinding | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        binding_id=binding_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    binding_id: str,
    *,
    client: AuthenticatedClient,
    body: AccountBindingAssignment,
) -> AppRoleBinding | StderrErrResponse | None:
    """Replace an account binding in the current org

    Args:
        account_id (str):
        binding_id (str):
        body (AccountBindingAssignment):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AppRoleBinding | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            binding_id=binding_id,
            client=client,
            body=body,
        )
    ).parsed
