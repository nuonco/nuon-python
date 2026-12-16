from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_aws_marketplace_enrollment_status import ServiceAWSMarketplaceEnrollmentStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAWSMarketplaceEnrollment")


@_attrs_define
class ServiceAWSMarketplaceEnrollment:
    """
    Attributes:
        account_id (str | Unset):
        agreement_id (str | Unset):
        install_id (str | Unset):
        launch_url (str | Unset):
        product_id (str | Unset):
        region (str | Unset):
        stack_name (str | Unset):
        status (ServiceAWSMarketplaceEnrollmentStatus | Unset):
    """

    account_id: str | Unset = UNSET
    agreement_id: str | Unset = UNSET
    install_id: str | Unset = UNSET
    launch_url: str | Unset = UNSET
    product_id: str | Unset = UNSET
    region: str | Unset = UNSET
    stack_name: str | Unset = UNSET
    status: ServiceAWSMarketplaceEnrollmentStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        agreement_id = self.agreement_id

        install_id = self.install_id

        launch_url = self.launch_url

        product_id = self.product_id

        region = self.region

        stack_name = self.stack_name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if agreement_id is not UNSET:
            field_dict["agreement_id"] = agreement_id
        if install_id is not UNSET:
            field_dict["install_id"] = install_id
        if launch_url is not UNSET:
            field_dict["launch_url"] = launch_url
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if region is not UNSET:
            field_dict["region"] = region
        if stack_name is not UNSET:
            field_dict["stack_name"] = stack_name
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        agreement_id = d.pop("agreement_id", UNSET)

        install_id = d.pop("install_id", UNSET)

        launch_url = d.pop("launch_url", UNSET)

        product_id = d.pop("product_id", UNSET)

        region = d.pop("region", UNSET)

        stack_name = d.pop("stack_name", UNSET)

        _status = d.pop("status", UNSET)
        status: ServiceAWSMarketplaceEnrollmentStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ServiceAWSMarketplaceEnrollmentStatus(_status)

        service_aws_marketplace_enrollment = cls(
            account_id=account_id,
            agreement_id=agreement_id,
            install_id=install_id,
            launch_url=launch_url,
            product_id=product_id,
            region=region,
            stack_name=stack_name,
            status=status,
        )

        service_aws_marketplace_enrollment.additional_properties = d
        return service_aws_marketplace_enrollment

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
