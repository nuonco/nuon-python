from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.service_install_phone_home_deprovision_request import ServiceInstallPhoneHomeDeprovisionRequest
from ...models.service_install_phone_home_deprovision_response import ServiceInstallPhoneHomeDeprovisionResponse
from ...models.stderr_err_response import StderrErrResponse
from ...types import Response


def _get_kwargs(
    install_id: str,
    phone_home_id: str,
    *,
    body: ServiceInstallPhoneHomeDeprovisionRequest,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/v1/installs/{install_id}/phone-home/{phone_home_id}/deprovision".format(
            install_id=quote(str(install_id), safe=""),
            phone_home_id=quote(str(phone_home_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse | None:
    if response.status_code == 200:
        response_200 = ServiceInstallPhoneHomeDeprovisionResponse.from_dict(response.json())

        return response_200

    if response.status_code == 400:
        response_400 = StderrErrResponse.from_dict(response.json())

        return response_400

    if response.status_code == 401:
        response_401 = StderrErrResponse.from_dict(response.json())

        return response_401

    if response.status_code == 500:
        response_500 = StderrErrResponse.from_dict(response.json())

        return response_500

    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx2.Response
) -> Response[ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    install_id: str,
    phone_home_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ServiceInstallPhoneHomeDeprovisionRequest,
) -> Response[ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse]:
    """deprovision an install from its stack

     Called by an AWS Marketplace install stack while it is being deleted. Starts a deprovision that
    needs no approval and reports its status, so the stack can wait for it before removing the roles the
    runner uses. Authenticated with the stack version's phone home token.

    Args:
        install_id (str):
        phone_home_id (str):
        body (ServiceInstallPhoneHomeDeprovisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        phone_home_id=phone_home_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    install_id: str,
    phone_home_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ServiceInstallPhoneHomeDeprovisionRequest,
) -> ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse | None:
    """deprovision an install from its stack

     Called by an AWS Marketplace install stack while it is being deleted. Starts a deprovision that
    needs no approval and reports its status, so the stack can wait for it before removing the roles the
    runner uses. Authenticated with the stack version's phone home token.

    Args:
        install_id (str):
        phone_home_id (str):
        body (ServiceInstallPhoneHomeDeprovisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse
    """

    return sync_detailed(
        install_id=install_id,
        phone_home_id=phone_home_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    install_id: str,
    phone_home_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ServiceInstallPhoneHomeDeprovisionRequest,
) -> Response[ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse]:
    """deprovision an install from its stack

     Called by an AWS Marketplace install stack while it is being deleted. Starts a deprovision that
    needs no approval and reports its status, so the stack can wait for it before removing the roles the
    runner uses. Authenticated with the stack version's phone home token.

    Args:
        install_id (str):
        phone_home_id (str):
        body (ServiceInstallPhoneHomeDeprovisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse]
    """

    kwargs = _get_kwargs(
        install_id=install_id,
        phone_home_id=phone_home_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    install_id: str,
    phone_home_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ServiceInstallPhoneHomeDeprovisionRequest,
) -> ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse | None:
    """deprovision an install from its stack

     Called by an AWS Marketplace install stack while it is being deleted. Starts a deprovision that
    needs no approval and reports its status, so the stack can wait for it before removing the roles the
    runner uses. Authenticated with the stack version's phone home token.

    Args:
        install_id (str):
        phone_home_id (str):
        body (ServiceInstallPhoneHomeDeprovisionRequest):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ServiceInstallPhoneHomeDeprovisionResponse | StderrErrResponse
    """

    return (
        await asyncio_detailed(
            install_id=install_id,
            phone_home_id=phone_home_id,
            client=client,
            body=body,
        )
    ).parsed
