from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx2

from ... import errors
from ...client import AuthenticatedClient, Client
from ...types import UNSET, Response, Unset


def _get_kwargs(
    app_id: str,
    config_id: str,
    *,
    s3_bucket_name: str,
    s3_bucket_region: str,
    s3_key_prefix: str | Unset = UNSET,
    agreement_check_url: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["s3_bucket_name"] = s3_bucket_name

    params["s3_bucket_region"] = s3_bucket_region

    params["s3_key_prefix"] = s3_key_prefix

    params["agreement_check_url"] = agreement_check_url

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/v1/apps/{app_id}/configs/{config_id}/aws-marketplace-package".format(
            app_id=quote(str(app_id), safe=""),
            config_id=quote(str(config_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Any | None:
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(*, client: AuthenticatedClient | Client, response: httpx2.Response) -> Response[Any]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    app_id: str,
    config_id: str,
    *,
    client: AuthenticatedClient,
    s3_bucket_name: str,
    s3_bucket_region: str,
    s3_key_prefix: str | Unset = UNSET,
    agreement_check_url: str | Unset = UNSET,
) -> Response[Any]:
    """get the AWS Marketplace package for an app config

     Returns a zip with the root CloudFormation template and every nested template it loads. Upload the
    zip contents to the bucket and key prefix given here, then submit the root template to AWS
    Marketplace. Nested stacks load through the MPS3BucketName, MPS3BucketRegion and MPS3KeyPrefix
    parameters, which default to these values.

    Args:
        app_id (str):
        config_id (str):
        s3_bucket_name (str):
        s3_bucket_region (str):
        s3_key_prefix (str | Unset):
        agreement_check_url (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        config_id=config_id,
        s3_bucket_name=s3_bucket_name,
        s3_bucket_region=s3_bucket_region,
        s3_key_prefix=s3_key_prefix,
        agreement_check_url=agreement_check_url,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


async def asyncio_detailed(
    app_id: str,
    config_id: str,
    *,
    client: AuthenticatedClient,
    s3_bucket_name: str,
    s3_bucket_region: str,
    s3_key_prefix: str | Unset = UNSET,
    agreement_check_url: str | Unset = UNSET,
) -> Response[Any]:
    """get the AWS Marketplace package for an app config

     Returns a zip with the root CloudFormation template and every nested template it loads. Upload the
    zip contents to the bucket and key prefix given here, then submit the root template to AWS
    Marketplace. Nested stacks load through the MPS3BucketName, MPS3BucketRegion and MPS3KeyPrefix
    parameters, which default to these values.

    Args:
        app_id (str):
        config_id (str):
        s3_bucket_name (str):
        s3_bucket_region (str):
        s3_key_prefix (str | Unset):
        agreement_check_url (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx2.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[Any]
    """

    kwargs = _get_kwargs(
        app_id=app_id,
        config_id=config_id,
        s3_bucket_name=s3_bucket_name,
        s3_bucket_region=s3_bucket_region,
        s3_key_prefix=s3_key_prefix,
        agreement_check_url=agreement_check_url,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)
