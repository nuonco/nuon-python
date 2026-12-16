from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_aws_marketplace_deployment_parameters_stack_inputs import (
        ServiceAWSMarketplaceDeploymentParametersStackInputs,
    )


T = TypeVar("T", bound="ServiceAWSMarketplaceDeploymentParameters")


@_attrs_define
class ServiceAWSMarketplaceDeploymentParameters:
    """
    Attributes:
        agreement_id (str | Unset):
        install_id (str | Unset):
        phone_home_id (str | Unset):
        phone_home_token (str | Unset):
        region (str | Unset):
        runner_id (str | Unset):
        stack_inputs (ServiceAWSMarketplaceDeploymentParametersStackInputs | Unset):
    """

    agreement_id: str | Unset = UNSET
    install_id: str | Unset = UNSET
    phone_home_id: str | Unset = UNSET
    phone_home_token: str | Unset = UNSET
    region: str | Unset = UNSET
    runner_id: str | Unset = UNSET
    stack_inputs: ServiceAWSMarketplaceDeploymentParametersStackInputs | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agreement_id = self.agreement_id

        install_id = self.install_id

        phone_home_id = self.phone_home_id

        phone_home_token = self.phone_home_token

        region = self.region

        runner_id = self.runner_id

        stack_inputs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stack_inputs, Unset):
            stack_inputs = self.stack_inputs.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agreement_id is not UNSET:
            field_dict["agreement_id"] = agreement_id
        if install_id is not UNSET:
            field_dict["install_id"] = install_id
        if phone_home_id is not UNSET:
            field_dict["phone_home_id"] = phone_home_id
        if phone_home_token is not UNSET:
            field_dict["phone_home_token"] = phone_home_token
        if region is not UNSET:
            field_dict["region"] = region
        if runner_id is not UNSET:
            field_dict["runner_id"] = runner_id
        if stack_inputs is not UNSET:
            field_dict["stack_inputs"] = stack_inputs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_aws_marketplace_deployment_parameters_stack_inputs import (
            ServiceAWSMarketplaceDeploymentParametersStackInputs,  # noqa: PLC0415
        )

        d = dict(src_dict)
        agreement_id = d.pop("agreement_id", UNSET)

        install_id = d.pop("install_id", UNSET)

        phone_home_id = d.pop("phone_home_id", UNSET)

        phone_home_token = d.pop("phone_home_token", UNSET)

        region = d.pop("region", UNSET)

        runner_id = d.pop("runner_id", UNSET)

        _stack_inputs = d.pop("stack_inputs", UNSET)
        stack_inputs: ServiceAWSMarketplaceDeploymentParametersStackInputs | Unset
        if isinstance(_stack_inputs, Unset):
            stack_inputs = UNSET
        else:
            stack_inputs = ServiceAWSMarketplaceDeploymentParametersStackInputs.from_dict(_stack_inputs)

        service_aws_marketplace_deployment_parameters = cls(
            agreement_id=agreement_id,
            install_id=install_id,
            phone_home_id=phone_home_id,
            phone_home_token=phone_home_token,
            region=region,
            runner_id=runner_id,
            stack_inputs=stack_inputs,
        )

        service_aws_marketplace_deployment_parameters.additional_properties = d
        return service_aws_marketplace_deployment_parameters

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
