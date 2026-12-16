from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.config_aws_marketplace_listing_pricing_dimension import ConfigAWSMarketplaceListingPricingDimension


T = TypeVar("T", bound="ConfigAWSMarketplaceListingPricing")


@_attrs_define
class ConfigAWSMarketplaceListingPricing:
    """
    Attributes:
        dimension (list[ConfigAWSMarketplaceListingPricingDimension] | Unset):
        model (str | Unset):
    """

    dimension: list[ConfigAWSMarketplaceListingPricingDimension] | Unset = UNSET
    model: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        dimension: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.dimension, Unset):
            dimension = []
            for dimension_item_data in self.dimension:
                dimension_item = dimension_item_data.to_dict()
                dimension.append(dimension_item)

        model = self.model

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if dimension is not UNSET:
            field_dict["dimension"] = dimension
        if model is not UNSET:
            field_dict["model"] = model

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.config_aws_marketplace_listing_pricing_dimension import (
            ConfigAWSMarketplaceListingPricingDimension,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _dimension = d.pop("dimension", UNSET)
        dimension: list[ConfigAWSMarketplaceListingPricingDimension] | Unset = UNSET
        if _dimension is not UNSET:
            dimension = []
            for dimension_item_data in _dimension:
                dimension_item = ConfigAWSMarketplaceListingPricingDimension.from_dict(dimension_item_data)

                dimension.append(dimension_item)

        model = d.pop("model", UNSET)

        config_aws_marketplace_listing_pricing = cls(
            dimension=dimension,
            model=model,
        )

        config_aws_marketplace_listing_pricing.additional_properties = d
        return config_aws_marketplace_listing_pricing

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
