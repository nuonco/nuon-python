from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_app_aws_marketplace_runner_image import AppAppAWSMarketplaceRunnerImage


T = TypeVar("T", bound="ServiceAWSMarketplaceRunnerImageRecorded")


@_attrs_define
class ServiceAWSMarketplaceRunnerImageRecorded:
    """
    Attributes:
        runner_image (AppAppAWSMarketplaceRunnerImage | Unset):
        updated_runner_groups (int | Unset):
    """

    runner_image: AppAppAWSMarketplaceRunnerImage | Unset = UNSET
    updated_runner_groups: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        runner_image: dict[str, Any] | Unset = UNSET
        if not isinstance(self.runner_image, Unset):
            runner_image = self.runner_image.to_dict()

        updated_runner_groups = self.updated_runner_groups

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if runner_image is not UNSET:
            field_dict["runner_image"] = runner_image
        if updated_runner_groups is not UNSET:
            field_dict["updated_runner_groups"] = updated_runner_groups

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_app_aws_marketplace_runner_image import AppAppAWSMarketplaceRunnerImage  # noqa: PLC0415

        d = dict(src_dict)
        _runner_image = d.pop("runner_image", UNSET)
        runner_image: AppAppAWSMarketplaceRunnerImage | Unset
        if isinstance(_runner_image, Unset):
            runner_image = UNSET
        else:
            runner_image = AppAppAWSMarketplaceRunnerImage.from_dict(_runner_image)

        updated_runner_groups = d.pop("updated_runner_groups", UNSET)

        service_aws_marketplace_runner_image_recorded = cls(
            runner_image=runner_image,
            updated_runner_groups=updated_runner_groups,
        )

        service_aws_marketplace_runner_image_recorded.additional_properties = d
        return service_aws_marketplace_runner_image_recorded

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
