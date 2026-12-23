from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_aws_marketplace_launch_status import ServiceAWSMarketplaceLaunchStatus
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_aws_marketplace_input import ServiceAWSMarketplaceInput
    from ..models.service_aws_marketplace_launch_step import ServiceAWSMarketplaceLaunchStep


T = TypeVar("T", bound="ServiceAWSMarketplaceLaunch")


@_attrs_define
class ServiceAWSMarketplaceLaunch:
    """
    Attributes:
        account_id (str | Unset):
        agreement_id (str | Unset):
        app_url (str | Unset):
        inputs (list[ServiceAWSMarketplaceInput] | Unset):
        install_id (str | Unset):
        product_id (str | Unset):
        region (str | Unset):
        stack_name (str | Unset): StackName and StackURL are the stack the buyer should delete while status is ended.
        stack_url (str | Unset):
        status (ServiceAWSMarketplaceLaunchStatus | Unset):
        steps (list[ServiceAWSMarketplaceLaunchStep] | Unset):
    """

    account_id: str | Unset = UNSET
    agreement_id: str | Unset = UNSET
    app_url: str | Unset = UNSET
    inputs: list[ServiceAWSMarketplaceInput] | Unset = UNSET
    install_id: str | Unset = UNSET
    product_id: str | Unset = UNSET
    region: str | Unset = UNSET
    stack_name: str | Unset = UNSET
    stack_url: str | Unset = UNSET
    status: ServiceAWSMarketplaceLaunchStatus | Unset = UNSET
    steps: list[ServiceAWSMarketplaceLaunchStep] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        agreement_id = self.agreement_id

        app_url = self.app_url

        inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = []
            for inputs_item_data in self.inputs:
                inputs_item = inputs_item_data.to_dict()
                inputs.append(inputs_item)

        install_id = self.install_id

        product_id = self.product_id

        region = self.region

        stack_name = self.stack_name

        stack_url = self.stack_url

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if agreement_id is not UNSET:
            field_dict["agreement_id"] = agreement_id
        if app_url is not UNSET:
            field_dict["app_url"] = app_url
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if install_id is not UNSET:
            field_dict["install_id"] = install_id
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if region is not UNSET:
            field_dict["region"] = region
        if stack_name is not UNSET:
            field_dict["stack_name"] = stack_name
        if stack_url is not UNSET:
            field_dict["stack_url"] = stack_url
        if status is not UNSET:
            field_dict["status"] = status
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_aws_marketplace_input import ServiceAWSMarketplaceInput  # noqa: PLC0415
        from ..models.service_aws_marketplace_launch_step import ServiceAWSMarketplaceLaunchStep  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        agreement_id = d.pop("agreement_id", UNSET)

        app_url = d.pop("app_url", UNSET)

        _inputs = d.pop("inputs", UNSET)
        inputs: list[ServiceAWSMarketplaceInput] | Unset = UNSET
        if _inputs is not UNSET:
            inputs = []
            for inputs_item_data in _inputs:
                inputs_item = ServiceAWSMarketplaceInput.from_dict(inputs_item_data)

                inputs.append(inputs_item)

        install_id = d.pop("install_id", UNSET)

        product_id = d.pop("product_id", UNSET)

        region = d.pop("region", UNSET)

        stack_name = d.pop("stack_name", UNSET)

        stack_url = d.pop("stack_url", UNSET)

        _status = d.pop("status", UNSET)
        status: ServiceAWSMarketplaceLaunchStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ServiceAWSMarketplaceLaunchStatus(_status)

        _steps = d.pop("steps", UNSET)
        steps: list[ServiceAWSMarketplaceLaunchStep] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = ServiceAWSMarketplaceLaunchStep.from_dict(steps_item_data)

                steps.append(steps_item)

        service_aws_marketplace_launch = cls(
            account_id=account_id,
            agreement_id=agreement_id,
            app_url=app_url,
            inputs=inputs,
            install_id=install_id,
            product_id=product_id,
            region=region,
            stack_name=stack_name,
            stack_url=stack_url,
            status=status,
            steps=steps,
        )

        service_aws_marketplace_launch.additional_properties = d
        return service_aws_marketplace_launch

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
