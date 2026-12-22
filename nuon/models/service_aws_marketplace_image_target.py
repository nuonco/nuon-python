from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAWSMarketplaceImageTarget")


@_attrs_define
class ServiceAWSMarketplaceImageTarget:
    """
    Attributes:
        build_id (str | Unset):
        destination (str | Unset):
        source (str | Unset):
    """

    build_id: str | Unset = UNSET
    destination: str | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        build_id = self.build_id

        destination = self.destination

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if destination is not UNSET:
            field_dict["destination"] = destination
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        build_id = d.pop("build_id", UNSET)

        destination = d.pop("destination", UNSET)

        source = d.pop("source", UNSET)

        service_aws_marketplace_image_target = cls(
            build_id=build_id,
            destination=destination,
            source=source,
        )

        service_aws_marketplace_image_target.additional_properties = d
        return service_aws_marketplace_image_target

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
