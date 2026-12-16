from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_enroll_aws_marketplace_subscription_request_inputs import (
        ServiceEnrollAWSMarketplaceSubscriptionRequestInputs,
    )


T = TypeVar("T", bound="ServiceEnrollAWSMarketplaceSubscriptionRequest")


@_attrs_define
class ServiceEnrollAWSMarketplaceSubscriptionRequest:
    """
    Attributes:
        agreement_id (str):
        registration_token (str):
        inputs (ServiceEnrollAWSMarketplaceSubscriptionRequestInputs | Unset):
        product_id (str | Unset):
        region (str | Unset):
    """

    agreement_id: str
    registration_token: str
    inputs: ServiceEnrollAWSMarketplaceSubscriptionRequestInputs | Unset = UNSET
    product_id: str | Unset = UNSET
    region: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agreement_id = self.agreement_id

        registration_token = self.registration_token

        inputs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.inputs, Unset):
            inputs = self.inputs.to_dict()

        product_id = self.product_id

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "agreement_id": agreement_id,
                "registration_token": registration_token,
            }
        )
        if inputs is not UNSET:
            field_dict["inputs"] = inputs
        if product_id is not UNSET:
            field_dict["product_id"] = product_id
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_enroll_aws_marketplace_subscription_request_inputs import (
            ServiceEnrollAWSMarketplaceSubscriptionRequestInputs,  # noqa: PLC0415
        )

        d = dict(src_dict)
        agreement_id = d.pop("agreement_id")

        registration_token = d.pop("registration_token")

        _inputs = d.pop("inputs", UNSET)
        inputs: ServiceEnrollAWSMarketplaceSubscriptionRequestInputs | Unset
        if isinstance(_inputs, Unset):
            inputs = UNSET
        else:
            inputs = ServiceEnrollAWSMarketplaceSubscriptionRequestInputs.from_dict(_inputs)

        product_id = d.pop("product_id", UNSET)

        region = d.pop("region", UNSET)

        service_enroll_aws_marketplace_subscription_request = cls(
            agreement_id=agreement_id,
            registration_token=registration_token,
            inputs=inputs,
            product_id=product_id,
            region=region,
        )

        service_enroll_aws_marketplace_subscription_request.additional_properties = d
        return service_enroll_aws_marketplace_subscription_request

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
