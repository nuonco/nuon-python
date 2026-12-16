from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAWSMarketplaceListingPackage")


@_attrs_define
class ServiceAWSMarketplaceListingPackage:
    """
    Attributes:
        app_config_id (str | Unset):
        change_set_id (str | Unset):
        hash_ (str | Unset):
        submitted_hash (str | Unset):
        submitted_product_id (str | Unset):
        template_url (str | Unset):
    """

    app_config_id: str | Unset = UNSET
    change_set_id: str | Unset = UNSET
    hash_: str | Unset = UNSET
    submitted_hash: str | Unset = UNSET
    submitted_product_id: str | Unset = UNSET
    template_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_config_id = self.app_config_id

        change_set_id = self.change_set_id

        hash_ = self.hash_

        submitted_hash = self.submitted_hash

        submitted_product_id = self.submitted_product_id

        template_url = self.template_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if change_set_id is not UNSET:
            field_dict["change_set_id"] = change_set_id
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if submitted_hash is not UNSET:
            field_dict["submitted_hash"] = submitted_hash
        if submitted_product_id is not UNSET:
            field_dict["submitted_product_id"] = submitted_product_id
        if template_url is not UNSET:
            field_dict["template_url"] = template_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_config_id = d.pop("app_config_id", UNSET)

        change_set_id = d.pop("change_set_id", UNSET)

        hash_ = d.pop("hash", UNSET)

        submitted_hash = d.pop("submitted_hash", UNSET)

        submitted_product_id = d.pop("submitted_product_id", UNSET)

        template_url = d.pop("template_url", UNSET)

        service_aws_marketplace_listing_package = cls(
            app_config_id=app_config_id,
            change_set_id=change_set_id,
            hash_=hash_,
            submitted_hash=submitted_hash,
            submitted_product_id=submitted_product_id,
            template_url=template_url,
        )

        service_aws_marketplace_listing_package.additional_properties = d
        return service_aws_marketplace_listing_package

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
