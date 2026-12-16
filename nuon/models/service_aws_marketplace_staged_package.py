from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAWSMarketplaceStagedPackage")


@_attrs_define
class ServiceAWSMarketplaceStagedPackage:
    """
    Attributes:
        bucket (str | Unset):
        bucket_region (str | Unset):
        change_set_id (str | Unset):
        changed (bool | Unset):
        delivery_option_id (str | Unset):
        hash_ (str | Unset):
        key_prefix (str | Unset):
        previous_hash (str | Unset):
        template_url (str | Unset):
    """

    bucket: str | Unset = UNSET
    bucket_region: str | Unset = UNSET
    change_set_id: str | Unset = UNSET
    changed: bool | Unset = UNSET
    delivery_option_id: str | Unset = UNSET
    hash_: str | Unset = UNSET
    key_prefix: str | Unset = UNSET
    previous_hash: str | Unset = UNSET
    template_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bucket = self.bucket

        bucket_region = self.bucket_region

        change_set_id = self.change_set_id

        changed = self.changed

        delivery_option_id = self.delivery_option_id

        hash_ = self.hash_

        key_prefix = self.key_prefix

        previous_hash = self.previous_hash

        template_url = self.template_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bucket is not UNSET:
            field_dict["bucket"] = bucket
        if bucket_region is not UNSET:
            field_dict["bucket_region"] = bucket_region
        if change_set_id is not UNSET:
            field_dict["change_set_id"] = change_set_id
        if changed is not UNSET:
            field_dict["changed"] = changed
        if delivery_option_id is not UNSET:
            field_dict["delivery_option_id"] = delivery_option_id
        if hash_ is not UNSET:
            field_dict["hash"] = hash_
        if key_prefix is not UNSET:
            field_dict["key_prefix"] = key_prefix
        if previous_hash is not UNSET:
            field_dict["previous_hash"] = previous_hash
        if template_url is not UNSET:
            field_dict["template_url"] = template_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        bucket = d.pop("bucket", UNSET)

        bucket_region = d.pop("bucket_region", UNSET)

        change_set_id = d.pop("change_set_id", UNSET)

        changed = d.pop("changed", UNSET)

        delivery_option_id = d.pop("delivery_option_id", UNSET)

        hash_ = d.pop("hash", UNSET)

        key_prefix = d.pop("key_prefix", UNSET)

        previous_hash = d.pop("previous_hash", UNSET)

        template_url = d.pop("template_url", UNSET)

        service_aws_marketplace_staged_package = cls(
            bucket=bucket,
            bucket_region=bucket_region,
            change_set_id=change_set_id,
            changed=changed,
            delivery_option_id=delivery_option_id,
            hash_=hash_,
            key_prefix=key_prefix,
            previous_hash=previous_hash,
            template_url=template_url,
        )

        service_aws_marketplace_staged_package.additional_properties = d
        return service_aws_marketplace_staged_package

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
