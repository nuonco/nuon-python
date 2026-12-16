from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AwsmarketplaceChangeSummary")


@_attrs_define
class AwsmarketplaceChangeSummary:
    """
    Attributes:
        change_name (str | Unset):
        change_type (str | Unset):
        entity_id (str | Unset):
        entity_type (str | Unset):
    """

    change_name: str | Unset = UNSET
    change_type: str | Unset = UNSET
    entity_id: str | Unset = UNSET
    entity_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        change_name = self.change_name

        change_type = self.change_type

        entity_id = self.entity_id

        entity_type = self.entity_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if change_name is not UNSET:
            field_dict["change_name"] = change_name
        if change_type is not UNSET:
            field_dict["change_type"] = change_type
        if entity_id is not UNSET:
            field_dict["entity_id"] = entity_id
        if entity_type is not UNSET:
            field_dict["entity_type"] = entity_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        change_name = d.pop("change_name", UNSET)

        change_type = d.pop("change_type", UNSET)

        entity_id = d.pop("entity_id", UNSET)

        entity_type = d.pop("entity_type", UNSET)

        awsmarketplace_change_summary = cls(
            change_name=change_name,
            change_type=change_type,
            entity_id=entity_id,
            entity_type=entity_type,
        )

        awsmarketplace_change_summary.additional_properties = d
        return awsmarketplace_change_summary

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
