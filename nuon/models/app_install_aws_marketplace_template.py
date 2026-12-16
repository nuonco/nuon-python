from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppInstallAWSMarketplaceTemplate")


@_attrs_define
class AppInstallAWSMarketplaceTemplate:
    """
    Attributes:
        key_prefix (str | Unset):
        region (str | Unset):
        reported_at (str | Unset):
        revision_id (str | Unset):
        stack_id (str | Unset):
    """

    key_prefix: str | Unset = UNSET
    region: str | Unset = UNSET
    reported_at: str | Unset = UNSET
    revision_id: str | Unset = UNSET
    stack_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key_prefix = self.key_prefix

        region = self.region

        reported_at = self.reported_at

        revision_id = self.revision_id

        stack_id = self.stack_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key_prefix is not UNSET:
            field_dict["key_prefix"] = key_prefix
        if region is not UNSET:
            field_dict["region"] = region
        if reported_at is not UNSET:
            field_dict["reported_at"] = reported_at
        if revision_id is not UNSET:
            field_dict["revision_id"] = revision_id
        if stack_id is not UNSET:
            field_dict["stack_id"] = stack_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key_prefix = d.pop("key_prefix", UNSET)

        region = d.pop("region", UNSET)

        reported_at = d.pop("reported_at", UNSET)

        revision_id = d.pop("revision_id", UNSET)

        stack_id = d.pop("stack_id", UNSET)

        app_install_aws_marketplace_template = cls(
            key_prefix=key_prefix,
            region=region,
            reported_at=reported_at,
            revision_id=revision_id,
            stack_id=stack_id,
        )

        app_install_aws_marketplace_template.additional_properties = d
        return app_install_aws_marketplace_template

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
