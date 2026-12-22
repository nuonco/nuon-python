from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_app_aws_marketplace_config_stack_input_defaults import (
        AppAppAWSMarketplaceConfigStackInputDefaults,
    )
    from ..models.config_aws_marketplace_listing_config import ConfigAWSMarketplaceListingConfig
    from ..models.config_aws_marketplace_workload_boundary import ConfigAWSMarketplaceWorkloadBoundary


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
        fulfillment_url (str | Unset):
        grace_period (str | Unset):
        id (str | Unset):
        launch_inputs (list[str] | Unset):
        launch_url (str | Unset):
        listing (ConfigAWSMarketplaceListingConfig | Unset):
        listing_branch (str | Unset):
        org_id (str | Unset):
        package_bucket_name (str | Unset):
        package_bucket_region (str | Unset):
        repository_prefix (str | Unset):
        resource_tag_domain (str | Unset):
        saas_product_id (str | Unset):
        seller_cloud_connection_id (str | Unset):
        stack_input_defaults (AppAppAWSMarketplaceConfigStackInputDefaults | Unset):
        updated_at (str | Unset):
        workload_boundaries (list[ConfigAWSMarketplaceWorkloadBoundary] | Unset):
    """

    app_config_id: str | Unset = UNSET
    app_id: str | Unset = UNSET
    auto_publish_templates: bool | Unset = UNSET
    buyer_inputs: list[str] | Unset = UNSET
    container_product_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    delivery_option_id: str | Unset = UNSET
    fulfillment_url: str | Unset = UNSET
    grace_period: str | Unset = UNSET
    id: str | Unset = UNSET
    launch_inputs: list[str] | Unset = UNSET
    launch_url: str | Unset = UNSET
    listing: ConfigAWSMarketplaceListingConfig | Unset = UNSET
    listing_branch: str | Unset = UNSET
    org_id: str | Unset = UNSET
    package_bucket_name: str | Unset = UNSET
    package_bucket_region: str | Unset = UNSET
    repository_prefix: str | Unset = UNSET
    resource_tag_domain: str | Unset = UNSET
    saas_product_id: str | Unset = UNSET
    seller_cloud_connection_id: str | Unset = UNSET
    stack_input_defaults: AppAppAWSMarketplaceConfigStackInputDefaults | Unset = UNSET
    updated_at: str | Unset = UNSET
    workload_boundaries: list[ConfigAWSMarketplaceWorkloadBoundary] | Unset = UNSET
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

        fulfillment_url = self.fulfillment_url

        grace_period = self.grace_period

        id = self.id

        launch_inputs: list[str] | Unset = UNSET
        if not isinstance(self.launch_inputs, Unset):
            launch_inputs = self.launch_inputs

        launch_url = self.launch_url

        listing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.listing, Unset):
            listing = self.listing.to_dict()

        listing_branch = self.listing_branch

        org_id = self.org_id

        package_bucket_name = self.package_bucket_name

        package_bucket_region = self.package_bucket_region

        repository_prefix = self.repository_prefix

        resource_tag_domain = self.resource_tag_domain

        saas_product_id = self.saas_product_id

        seller_cloud_connection_id = self.seller_cloud_connection_id

        stack_input_defaults: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stack_input_defaults, Unset):
            stack_input_defaults = self.stack_input_defaults.to_dict()

        updated_at = self.updated_at

        workload_boundaries: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.workload_boundaries, Unset):
            workload_boundaries = []
            for workload_boundaries_item_data in self.workload_boundaries:
                workload_boundaries_item = workload_boundaries_item_data.to_dict()
                workload_boundaries.append(workload_boundaries_item)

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
        if fulfillment_url is not UNSET:
            field_dict["fulfillment_url"] = fulfillment_url
        if grace_period is not UNSET:
            field_dict["grace_period"] = grace_period
        if id is not UNSET:
            field_dict["id"] = id
        if launch_inputs is not UNSET:
            field_dict["launch_inputs"] = launch_inputs
        if launch_url is not UNSET:
            field_dict["launch_url"] = launch_url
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
        if resource_tag_domain is not UNSET:
            field_dict["resource_tag_domain"] = resource_tag_domain
        if saas_product_id is not UNSET:
            field_dict["saas_product_id"] = saas_product_id
        if seller_cloud_connection_id is not UNSET:
            field_dict["seller_cloud_connection_id"] = seller_cloud_connection_id
        if stack_input_defaults is not UNSET:
            field_dict["stack_input_defaults"] = stack_input_defaults
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if workload_boundaries is not UNSET:
            field_dict["workload_boundaries"] = workload_boundaries

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_app_aws_marketplace_config_stack_input_defaults import (
            AppAppAWSMarketplaceConfigStackInputDefaults,  # noqa: PLC0415
        )
        from ..models.config_aws_marketplace_listing_config import ConfigAWSMarketplaceListingConfig  # noqa: PLC0415
        from ..models.config_aws_marketplace_workload_boundary import ConfigAWSMarketplaceWorkloadBoundary  # noqa: PLC0415

        d = dict(src_dict)
        app_config_id = d.pop("app_config_id", UNSET)

        app_id = d.pop("app_id", UNSET)

        auto_publish_templates = d.pop("auto_publish_templates", UNSET)

        buyer_inputs = cast(list[str], d.pop("buyer_inputs", UNSET))

        container_product_id = d.pop("container_product_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        delivery_option_id = d.pop("delivery_option_id", UNSET)

        fulfillment_url = d.pop("fulfillment_url", UNSET)

        grace_period = d.pop("grace_period", UNSET)

        id = d.pop("id", UNSET)

        launch_inputs = cast(list[str], d.pop("launch_inputs", UNSET))

        launch_url = d.pop("launch_url", UNSET)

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

        resource_tag_domain = d.pop("resource_tag_domain", UNSET)

        saas_product_id = d.pop("saas_product_id", UNSET)

        seller_cloud_connection_id = d.pop("seller_cloud_connection_id", UNSET)

        _stack_input_defaults = d.pop("stack_input_defaults", UNSET)
        stack_input_defaults: AppAppAWSMarketplaceConfigStackInputDefaults | Unset
        if isinstance(_stack_input_defaults, Unset):
            stack_input_defaults = UNSET
        else:
            stack_input_defaults = AppAppAWSMarketplaceConfigStackInputDefaults.from_dict(_stack_input_defaults)

        updated_at = d.pop("updated_at", UNSET)

        _workload_boundaries = d.pop("workload_boundaries", UNSET)
        workload_boundaries: list[ConfigAWSMarketplaceWorkloadBoundary] | Unset = UNSET
        if _workload_boundaries is not UNSET:
            workload_boundaries = []
            for workload_boundaries_item_data in _workload_boundaries:
                workload_boundaries_item = ConfigAWSMarketplaceWorkloadBoundary.from_dict(workload_boundaries_item_data)

                workload_boundaries.append(workload_boundaries_item)

        app_app_aws_marketplace_config = cls(
            app_config_id=app_config_id,
            app_id=app_id,
            auto_publish_templates=auto_publish_templates,
            buyer_inputs=buyer_inputs,
            container_product_id=container_product_id,
            created_at=created_at,
            created_by_id=created_by_id,
            delivery_option_id=delivery_option_id,
            fulfillment_url=fulfillment_url,
            grace_period=grace_period,
            id=id,
            launch_inputs=launch_inputs,
            launch_url=launch_url,
            listing=listing,
            listing_branch=listing_branch,
            org_id=org_id,
            package_bucket_name=package_bucket_name,
            package_bucket_region=package_bucket_region,
            repository_prefix=repository_prefix,
            resource_tag_domain=resource_tag_domain,
            saas_product_id=saas_product_id,
            seller_cloud_connection_id=seller_cloud_connection_id,
            stack_input_defaults=stack_input_defaults,
            updated_at=updated_at,
            workload_boundaries=workload_boundaries,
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
