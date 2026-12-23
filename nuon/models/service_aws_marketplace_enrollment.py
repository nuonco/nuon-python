from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_aws_marketplace_enrollment_status import ServiceAWSMarketplaceEnrollmentStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_aws_marketplace_input import ServiceAWSMarketplaceInput
    from ..models.service_aws_marketplace_region import ServiceAWSMarketplaceRegion


T = TypeVar("T", bound="ServiceAWSMarketplaceEnrollment")


@_attrs_define
class ServiceAWSMarketplaceEnrollment:
    """
    Attributes:
        account_id (str | Unset):
        add_on_url (str | Unset): AddOnURL is where the buyer subscribes to the container add-on while status is
            addon_required.
        agreement_id (str | Unset):
        inputs (list[ServiceAWSMarketplaceInput] | Unset): Inputs and Regions are what to ask the buyer for while status
            is region_required.
        install_id (str | Unset):
        launch_url (str | Unset):
        product_id (str | Unset):
        region (str | Unset):
        regions (list[ServiceAWSMarketplaceRegion] | Unset):
        stack_name (str | Unset):
        stack_url (str | Unset): StackURL is where the buyer deletes the stack while status is ended.
        status (ServiceAWSMarketplaceEnrollmentStatus | Unset):
    """

    account_id: str | Unset = UNSET
    add_on_url: str | Unset = UNSET
    agreement_id: str | Unset = UNSET
    inputs: list[ServiceAWSMarketplaceInput] | Unset = UNSET
    install_id: str | Unset = UNSET
    launch_url: str | Unset = UNSET
    product_id: str | Unset = UNSET
    region: str | Unset = UNSET
    regions: list[ServiceAWSMarketplaceRegion] | Unset = UNSET
    stack_name: str | Unset = UNSET
    stack_url: str | Unset = UNSET
    status: ServiceAWSMarketplaceEnrollmentStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        add_on_url = self.add_on_url

        agreement_id = self.agreement_id

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        install_id = self.install_id

        launch_url = self.launch_url

        product_id = self.product_id

        region = self.region

        regions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.regions, Unset):
            regions = []
            for regions_item_data in self.regions:
                regions_item = regions_item_data.to_dict()
                regions.append(regions_item)

        stack_name = self.stack_name

        stack_url = self.stack_url

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if add_on_url is not UNSET:
            field_dict["add_on_url"] = add_on_url
        if agreement_id is not UNSET:
            field_dict["agreement_id"] = agreement_id
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if install_id is not UNSET:
            field_dict["install_id"] = install_id
        if launch_url is not UNSET:
            field_dict["launch_url"] = launch_url
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if region is not UNSET:
            field_dict["region"] = region
        if regions is not UNSET:
            field_dict["regions"] = regions
        if stack_name is not UNSET:
            field_dict["stack_name"] = stack_name
        if stack_url is not UNSET:
            field_dict["stack_url"] = stack_url
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_aws_marketplace_input import ServiceAWSMarketplaceInput  # noqa: PLC0415
        from ..models.service_aws_marketplace_region import ServiceAWSMarketplaceRegion  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        add_on_url = d.pop("add_on_url", UNSET)

        agreement_id = d.pop("agreement_id", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[ServiceAWSMarketplaceInput] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = ServiceAWSMarketplaceInput.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        install_id = d.pop("install_id", UNSET)

        launch_url = d.pop("launch_url", UNSET)

        product_id = d.pop("product_id", UNSET)

        region = d.pop("region", UNSET)

        _regions = d.pop("regions", UNSET)
        regions: list[ServiceAWSMarketplaceRegion] | Unset = UNSET
        if _regions is not UNSET:
            regions = []
            for regions_item_data in _regions:
                regions_item = ServiceAWSMarketplaceRegion.from_dict(regions_item_data)

                regions.append(regions_item)

        stack_name = d.pop("stack_name", UNSET)

        stack_url = d.pop("stack_url", UNSET)

        _status = d.pop("status", UNSET)
        status: ServiceAWSMarketplaceEnrollmentStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ServiceAWSMarketplaceEnrollmentStatus(_status)

        service_aws_marketplace_enrollment = cls(
            account_id=account_id,
            add_on_url=add_on_url,
            agreement_id=agreement_id,
            inputs=inputs,
            install_id=install_id,
            launch_url=launch_url,
            product_id=product_id,
            region=region,
            regions=regions,
            stack_name=stack_name,
            stack_url=stack_url,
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
