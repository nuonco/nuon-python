from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.account_account_access import AccountAccountAccess
from ...models.account_set_account_access_request import AccountSetAccountAccessRequest
from ...models.service_access_error_response import ServiceAccessErrorResponse
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    account_id: str,
    *,
    body: AccountSetAccountAccessRequest,
    if_match: str,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    headers["If-Match"] = if_match

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/v1/accounts/{account_id}/access".format(
            account_id=quote(str(account_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = AccountAccountAccess.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = ServiceAccessErrorResponse.from_dict(response.json())

        return response_400

    if response.status_code == 403:
        response_403 = ServiceAccessErrorResponse.from_dict(response.json())

        return response_403

    if response.status_code == 404:
        response_404 = ServiceAccessErrorResponse.from_dict(response.json())

        return response_404

    if response.status_code == 409:
        response_409 = ServiceAccessErrorResponse.from_dict(response.json())

        return response_409

    if response.status_code == 412:
        response_412 = ServiceAccessErrorResponse.from_dict(response.json())

        return response_412

    if response.status_code == 428:
        response_428 = ServiceAccessErrorResponse.from_dict(response.json())

        return response_428

    if response.status_code == 500:
        response_500 = StderrErrResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    body: AccountSetAccountAccessRequest,
    if_match: str,
) -> Response[AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse]:
    """Atomically replace the complete editable account binding set

     Retain an existing binding by binding_id; new entries use role_id and scope. Protected bindings are
    not submitted. Missing/null bindings are invalid. Conflicts require review, never an automatic
    retry.

    Args:
        account_id (str):
        if_match (str):
        body (AccountSetAccountAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        body=body,
        if_match=if_match,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    account_id: str,
    *,
    client: AuthenticatedClient,
    body: AccountSetAccountAccessRequest,
    if_match: str,
) -> AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse | None:
    """Atomically replace the complete editable account binding set

     Retain an existing binding by binding_id; new entries use role_id and scope. Protected bindings are
    not submitted. Missing/null bindings are invalid. Conflicts require review, never an automatic
    retry.

    Args:
        account_id (str):
        if_match (str):
        body (AccountSetAccountAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse
    """

    return sync_detailed(
        account_id=account_id,
        client=client,
        body=body,
        if_match=if_match,
    ).parsed


async def asyncio_detailed(
    account_id: str,
    *,
    client: AuthenticatedClient,
    body: AccountSetAccountAccessRequest,
    if_match: str,
) -> Response[AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse]:
    """Atomically replace the complete editable account binding set

     Retain an existing binding by binding_id; new entries use role_id and scope. Protected bindings are
    not submitted. Missing/null bindings are invalid. Conflicts require review, never an automatic
    retry.

    Args:
        account_id (str):
        if_match (str):
        body (AccountSetAccountAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        account_id=account_id,
        body=body,
        if_match=if_match,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    account_id: str,
    *,
    client: AuthenticatedClient,
    body: AccountSetAccountAccessRequest,
    if_match: str,
) -> AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse | None:
    """Atomically replace the complete editable account binding set

     Retain an existing binding by binding_id; new entries use role_id and scope. Protected bindings are
    not submitted. Missing/null bindings are invalid. Conflicts require review, never an automatic
    retry.

    Args:
        account_id (str):
        if_match (str):
        body (AccountSetAccountAccessRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AccountAccountAccess | ServiceAccessErrorResponse | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            account_id=account_id,
            client=client,
            body=body,
            if_match=if_match,
        )
    ).parsed
