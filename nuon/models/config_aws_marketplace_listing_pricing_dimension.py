from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ConfigAWSMarketplaceListingPricingDimension")


@_attrs_define
class ConfigAWSMarketplaceListingPricingDimension:
    """
    Attributes:
        key (str | Unset):
        name (str | Unset):
        price_12_months (int | Unset):
        unit (str | Unset):
    """

    key: str | Unset = UNSET
    name: str | Unset = UNSET
    price_12_months: int | Unset = UNSET
    unit: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        key = self.key

        name = self.name

        price_12_months = self.price_12_months

        unit = self.unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if key is not UNSET:
            field_dict["key"] = key
        if name is not UNSET:
            field_dict["name"] = name
        if price_12_months is not UNSET:
            field_dict["price_12_months"] = price_12_months
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        key = d.pop("key", UNSET)

        name = d.pop("name", UNSET)

        price_12_months = d.pop("price_12_months", UNSET)

        unit = d.pop("unit", UNSET)

        config_aws_marketplace_listing_pricing_dimension = cls(
            key=key,
            name=name,
            price_12_months=price_12_months,
            unit=unit,
        )

        config_aws_marketplace_listing_pricing_dimension.additional_properties = d
        return config_aws_marketplace_listing_pricing_dimension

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
