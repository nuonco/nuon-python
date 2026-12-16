from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.config_aws_marketplace_listing_pricing import ConfigAWSMarketplaceListingPricing


T = TypeVar("T", bound="ConfigAWSMarketplaceListingConfig")


@_attrs_define
class ConfigAWSMarketplaceListingConfig:
    """
    Attributes:
        allowlist (list[str] | Unset):
        categories (list[str] | Unset):
        eula (str | Unset):
        highlights (list[str] | Unset):
        logo_url (str | Unset):
        long_description (str | Unset):
        pricing (ConfigAWSMarketplaceListingPricing | Unset):
        short_description (str | Unset):
        support (str | Unset):
        title (str | Unset):
        visibility (str | Unset):
    """

    allowlist: list[str] | Unset = UNSET
    categories: list[str] | Unset = UNSET
    eula: str | Unset = UNSET
    highlights: list[str] | Unset = UNSET
    logo_url: str | Unset = UNSET
    long_description: str | Unset = UNSET
    pricing: ConfigAWSMarketplaceListingPricing | Unset = UNSET
    short_description: str | Unset = UNSET
    support: str | Unset = UNSET
    title: str | Unset = UNSET
    visibility: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        allowlist: list[str] | Unset = UNSET
        if not isinstance(self.allowlist, Unset):
            allowlist = self.allowlist

        categories: list[str] | Unset = UNSET
        if not isinstance(self.categories, Unset):
            categories = self.categories

        eula = self.eula

        highlights: list[str] | Unset = UNSET
        if not isinstance(self.highlights, Unset):
            highlights = self.highlights

        logo_url = self.logo_url

        long_description = self.long_description

        pricing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pricing, Unset):
            pricing = self.pricing.to_dict()

        short_description = self.short_description

        support = self.support

        title = self.title

        visibility = self.visibility

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if allowlist is not UNSET:
            field_dict["allowlist"] = allowlist
        if categories is not UNSET:
            field_dict["categories"] = categories
        if eula is not UNSET:
            field_dict["eula"] = eula
        if highlights is not UNSET:
            field_dict["highlights"] = highlights
        if logo_url is not UNSET:
            field_dict["logo_url"] = logo_url
        if long_description is not UNSET:
            field_dict["long_description"] = long_description
        if pricing is not UNSET:
            field_dict["pricing"] = pricing
        if short_description is not UNSET:
            field_dict["short_description"] = short_description
        if support is not UNSET:
            field_dict["support"] = support
        if title is not UNSET:
            field_dict["title"] = title
        if visibility is not UNSET:
            field_dict["visibility"] = visibility

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.config_aws_marketplace_listing_pricing import ConfigAWSMarketplaceListingPricing  # noqa: PLC0415

        d = dict(src_dict)
        allowlist = cast(list[str], d.pop("allowlist", UNSET))

        categories = cast(list[str], d.pop("categories", UNSET))

        eula = d.pop("eula", UNSET)

        highlights = cast(list[str], d.pop("highlights", UNSET))

        logo_url = d.pop("logo_url", UNSET)

        long_description = d.pop("long_description", UNSET)

        _pricing = d.pop("pricing", UNSET)
        pricing: ConfigAWSMarketplaceListingPricing | Unset
        if isinstance(_pricing, Unset):
            pricing = UNSET
        else:
            pricing = ConfigAWSMarketplaceListingPricing.from_dict(_pricing)

        short_description = d.pop("short_description", UNSET)

        support = d.pop("support", UNSET)

        title = d.pop("title", UNSET)

        visibility = d.pop("visibility", UNSET)

        config_aws_marketplace_listing_config = cls(
            allowlist=allowlist,
            categories=categories,
            eula=eula,
            highlights=highlights,
            logo_url=logo_url,
            long_description=long_description,
            pricing=pricing,
            short_description=short_description,
            support=support,
            title=title,
            visibility=visibility,
        )

        config_aws_marketplace_listing_config.additional_properties = d
        return config_aws_marketplace_listing_config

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
