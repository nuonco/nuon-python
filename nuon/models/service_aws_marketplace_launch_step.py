from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_aws_marketplace_launch_step_status import ServiceAWSMarketplaceLaunchStepStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAWSMarketplaceLaunchStep")


@_attrs_define
class ServiceAWSMarketplaceLaunchStep:
    """
    Attributes:
        label (str | Unset):
        status (ServiceAWSMarketplaceLaunchStepStatus | Unset):
    """

    label: str | Unset = UNSET
    status: ServiceAWSMarketplaceLaunchStepStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label = self.label

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if label is not UNSET:
            field_dict["label"] = label
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        label = d.pop("label", UNSET)

        _status = d.pop("status", UNSET)
        status: ServiceAWSMarketplaceLaunchStepStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = ServiceAWSMarketplaceLaunchStepStatus(_status)

        service_aws_marketplace_launch_step = cls(
            label=label,
            status=status,
        )

        service_aws_marketplace_launch_step.additional_properties = d
        return service_aws_marketplace_launch_step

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
