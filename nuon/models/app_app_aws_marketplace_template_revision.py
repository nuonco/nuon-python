from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppAppAWSMarketplaceTemplateRevision")


@_attrs_define
class AppAppAWSMarketplaceTemplateRevision:
    """
    Attributes:
        app_config_id (str | Unset):
        app_id (str | Unset):
        change_set_id (str | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        delivery_option_id (str | Unset):
        id (str | Unset):
        install_count (int | Unset):
        key_prefix (str | Unset):
        marketplace_template_url (str | Unset):
        newest (bool | Unset):
        org_id (str | Unset):
        package_hash (str | Unset):
        retire_change_set_id (str | Unset):
        retired_at (str | Unset):
        saas_product_id (str | Unset):
        status (str | Unset):
        template_url (str | Unset):
        title (str | Unset):
        updated_at (str | Unset):
    """

    app_config_id: str | Unset = UNSET
    app_id: str | Unset = UNSET
    change_set_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    delivery_option_id: str | Unset = UNSET
    id: str | Unset = UNSET
    install_count: int | Unset = UNSET
    key_prefix: str | Unset = UNSET
    marketplace_template_url: str | Unset = UNSET
    newest: bool | Unset = UNSET
    org_id: str | Unset = UNSET
    package_hash: str | Unset = UNSET
    retire_change_set_id: str | Unset = UNSET
    retired_at: str | Unset = UNSET
    saas_product_id: str | Unset = UNSET
    status: str | Unset = UNSET
    template_url: str | Unset = UNSET
    title: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_config_id = self.app_config_id

        app_id = self.app_id

        change_set_id = self.change_set_id

        created_at = self.created_at

        created_by_id = self.created_by_id

        delivery_option_id = self.delivery_option_id

        id = self.id

        install_count = self.install_count

        key_prefix = self.key_prefix

        marketplace_template_url = self.marketplace_template_url

        newest = self.newest

        org_id = self.org_id

        package_hash = self.package_hash

        retire_change_set_id = self.retire_change_set_id

        retired_at = self.retired_at

        saas_product_id = self.saas_product_id

        status = self.status

        template_url = self.template_url

        title = self.title

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if change_set_id is not UNSET:
            field_dict["change_set_id"] = change_set_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if delivery_option_id is not UNSET:
            field_dict["delivery_option_id"] = delivery_option_id
        if id is not UNSET:
            field_dict["id"] = id
        if install_count is not UNSET:
            field_dict["install_count"] = install_count
        if key_prefix is not UNSET:
            field_dict["key_prefix"] = key_prefix
        if marketplace_template_url is not UNSET:
            field_dict["marketplace_template_url"] = marketplace_template_url
        if newest is not UNSET:
            field_dict["newest"] = newest
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if package_hash is not UNSET:
            field_dict["package_hash"] = package_hash
        if retire_change_set_id is not UNSET:
            field_dict["retire_change_set_id"] = retire_change_set_id
        if retired_at is not UNSET:
            field_dict["retired_at"] = retired_at
        if saas_product_id is not UNSET:
            field_dict["saas_product_id"] = saas_product_id
        if status is not UNSET:
            field_dict["status"] = status
        if template_url is not UNSET:
            field_dict["template_url"] = template_url
        if title is not UNSET:
            field_dict["title"] = title
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_config_id = d.pop("app_config_id", UNSET)

        app_id = d.pop("app_id", UNSET)

        change_set_id = d.pop("change_set_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        delivery_option_id = d.pop("delivery_option_id", UNSET)

        id = d.pop("id", UNSET)

        install_count = d.pop("install_count", UNSET)

        key_prefix = d.pop("key_prefix", UNSET)

        marketplace_template_url = d.pop("marketplace_template_url", UNSET)

        newest = d.pop("newest", UNSET)

        org_id = d.pop("org_id", UNSET)

        package_hash = d.pop("package_hash", UNSET)

        retire_change_set_id = d.pop("retire_change_set_id", UNSET)

        retired_at = d.pop("retired_at", UNSET)

        saas_product_id = d.pop("saas_product_id", UNSET)

        status = d.pop("status", UNSET)

        template_url = d.pop("template_url", UNSET)

        title = d.pop("title", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        app_app_aws_marketplace_template_revision = cls(
            app_config_id=app_config_id,
            app_id=app_id,
            change_set_id=change_set_id,
            created_at=created_at,
            created_by_id=created_by_id,
            delivery_option_id=delivery_option_id,
            id=id,
            install_count=install_count,
            key_prefix=key_prefix,
            marketplace_template_url=marketplace_template_url,
            newest=newest,
            org_id=org_id,
            package_hash=package_hash,
            retire_change_set_id=retire_change_set_id,
            retired_at=retired_at,
            saas_product_id=saas_product_id,
            status=status,
            template_url=template_url,
            title=title,
            updated_at=updated_at,
        )

        app_app_aws_marketplace_template_revision.additional_properties = d
        return app_app_aws_marketplace_template_revision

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
