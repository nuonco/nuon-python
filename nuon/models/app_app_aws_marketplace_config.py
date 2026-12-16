from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.config_aws_marketplace_listing_config import ConfigAWSMarketplaceListingConfig


T = TypeVar("T", bound="AppAppAWSMarketplaceConfig")


@_attrs_define
class AppAppAWSMarketplaceConfig:
    """
    Attributes:
        app_config_id (str | Unset):
        app_id (str | Unset):
        auto_publish_templates (bool | Unset):
        buyer_inputs (list[str] | Unset):
        container_product_id (str | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        delivery_option_id (str | Unset):
        direct_ecr_pull (bool | Unset):
        grace_period (str | Unset):
        id (str | Unset):
        listing (ConfigAWSMarketplaceListingConfig | Unset):
        listing_branch (str | Unset):
        org_id (str | Unset):
        package_bucket_name (str | Unset):
        package_bucket_region (str | Unset):
        repository_prefix (str | Unset):
        saas_product_id (str | Unset):
        seller_cloud_connection_id (str | Unset):
        updated_at (str | Unset):
    """

    app_config_id: str | Unset = UNSET
    app_id: str | Unset = UNSET
    auto_publish_templates: bool | Unset = UNSET
    buyer_inputs: list[str] | Unset = UNSET
    container_product_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    delivery_option_id: str | Unset = UNSET
    direct_ecr_pull: bool | Unset = UNSET
    grace_period: str | Unset = UNSET
    id: str | Unset = UNSET
    listing: ConfigAWSMarketplaceListingConfig | Unset = UNSET
    listing_branch: str | Unset = UNSET
    org_id: str | Unset = UNSET
    package_bucket_name: str | Unset = UNSET
    package_bucket_region: str | Unset = UNSET
    repository_prefix: str | Unset = UNSET
    saas_product_id: str | Unset = UNSET
    seller_cloud_connection_id: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_config_id = self.app_config_id

        app_id = self.app_id

        auto_publish_templates = self.auto_publish_templates

        buyer_inputs: list[str] | Unset = UNSET
        if not isinstance(self.buyer_inputs, Unset):
            buyer_inputs = self.buyer_inputs

        container_product_id = self.container_product_id

        created_at = self.created_at

        created_by_id = self.created_by_id

        delivery_option_id = self.delivery_option_id

        direct_ecr_pull = self.direct_ecr_pull

        grace_period = self.grace_period

        id = self.id

        listing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.listing, Unset):
            listing = self.listing.to_dict()

        listing_branch = self.listing_branch

        org_id = self.org_id

        package_bucket_name = self.package_bucket_name

        package_bucket_region = self.package_bucket_region

        repository_prefix = self.repository_prefix

        saas_product_id = self.saas_product_id

        seller_cloud_connection_id = self.seller_cloud_connection_id

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if auto_publish_templates is not UNSET:
            field_dict["auto_publish_templates"] = auto_publish_templates
        if buyer_inputs is not UNSET:
            field_dict["buyer_inputs"] = buyer_inputs
        if container_product_id is not UNSET:
            field_dict["container_product_id"] = container_product_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if delivery_option_id is not UNSET:
            field_dict["delivery_option_id"] = delivery_option_id
        if direct_ecr_pull is not UNSET:
            field_dict["direct_ecr_pull"] = direct_ecr_pull
        if grace_period is not UNSET:
            field_dict["grace_period"] = grace_period
        if id is not UNSET:
            field_dict["id"] = id
        if listing is not UNSET:
            field_dict["listing"] = listing
        if listing_branch is not UNSET:
            field_dict["listing_branch"] = listing_branch
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if package_bucket_name is not UNSET:
            field_dict["package_bucket_name"] = package_bucket_name
        if package_bucket_region is not UNSET:
            field_dict["package_bucket_region"] = package_bucket_region
        if repository_prefix is not UNSET:
            field_dict["repository_prefix"] = repository_prefix
        if saas_product_id is not UNSET:
            field_dict["saas_product_id"] = saas_product_id
        if seller_cloud_connection_id is not UNSET:
            field_dict["seller_cloud_connection_id"] = seller_cloud_connection_id
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.config_aws_marketplace_listing_config import ConfigAWSMarketplaceListingConfig  # noqa: PLC0415

        d = dict(src_dict)
        app_config_id = d.pop("app_config_id", UNSET)

        app_id = d.pop("app_id", UNSET)

        auto_publish_templates = d.pop("auto_publish_templates", UNSET)

        buyer_inputs = cast(list[str], d.pop("buyer_inputs", UNSET))

        container_product_id = d.pop("container_product_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        delivery_option_id = d.pop("delivery_option_id", UNSET)

        direct_ecr_pull = d.pop("direct_ecr_pull", UNSET)

        grace_period = d.pop("grace_period", UNSET)

        id = d.pop("id", UNSET)

        _listing = d.pop("listing", UNSET)
        listing: ConfigAWSMarketplaceListingConfig | Unset
        if isinstance(_listing, Unset):
            listing = UNSET
        else:
            listing = ConfigAWSMarketplaceListingConfig.from_dict(_listing)

        listing_branch = d.pop("listing_branch", UNSET)

        org_id = d.pop("org_id", UNSET)

        package_bucket_name = d.pop("package_bucket_name", UNSET)

        package_bucket_region = d.pop("package_bucket_region", UNSET)

        repository_prefix = d.pop("repository_prefix", UNSET)

        saas_product_id = d.pop("saas_product_id", UNSET)

        seller_cloud_connection_id = d.pop("seller_cloud_connection_id", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        app_app_aws_marketplace_config = cls(
            app_config_id=app_config_id,
            app_id=app_id,
            auto_publish_templates=auto_publish_templates,
            buyer_inputs=buyer_inputs,
            container_product_id=container_product_id,
            created_at=created_at,
            created_by_id=created_by_id,
            delivery_option_id=delivery_option_id,
            direct_ecr_pull=direct_ecr_pull,
            grace_period=grace_period,
            id=id,
            listing=listing,
            listing_branch=listing_branch,
            org_id=org_id,
            package_bucket_name=package_bucket_name,
            package_bucket_region=package_bucket_region,
            repository_prefix=repository_prefix,
            saas_product_id=saas_product_id,
            seller_cloud_connection_id=seller_cloud_connection_id,
            updated_at=updated_at,
        )

        app_app_aws_marketplace_config.additional_properties = d
        return app_app_aws_marketplace_config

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
