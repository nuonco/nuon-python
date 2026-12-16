from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_app_aws_marketplace_change_set import AppAppAWSMarketplaceChangeSet
    from ..models.app_app_aws_marketplace_listing import AppAppAWSMarketplaceListing
    from ..models.service_aws_marketplace_delivery_option import ServiceAWSMarketplaceDeliveryOption
    from ..models.service_aws_marketplace_drift import ServiceAWSMarketplaceDrift
    from ..models.service_aws_marketplace_listing_package import ServiceAWSMarketplaceListingPackage


T = TypeVar("T", bound="ServiceAWSMarketplaceListing")


@_attrs_define
class ServiceAWSMarketplaceListing:
    """
    Attributes:
        app_config_id (str | Unset):
        auto_publish_templates (bool | Unset):
        checked_at (str | Unset):
        container_product_id (str | Unset):
        delivery_option_id (str | Unset):
        delivery_options (list[ServiceAWSMarketplaceDeliveryOption] | Unset):
        drift (list[ServiceAWSMarketplaceDrift] | Unset):
        expected_fulfillment_url (str | Unset):
        expected_launch_url (str | Unset):
        latest_change_set (AppAppAWSMarketplaceChangeSet | Unset):
        latest_package (ServiceAWSMarketplaceListingPackage | Unset):
        listing_configured (bool | Unset):
        live_error (str | Unset):
        managed_listing (AppAppAWSMarketplaceListing | Unset):
        product_title (str | Unset):
        saas_product_id (str | Unset):
        seller_cloud_connection_id (str | Unset):
        seller_connection_message (str | Unset):
        seller_connection_status (str | Unset):
        status (str | Unset):
        status_description (str | Unset):
        visibility (str | Unset):
    """

    app_config_id: str | Unset = UNSET
    auto_publish_templates: bool | Unset = UNSET
    checked_at: str | Unset = UNSET
    container_product_id: str | Unset = UNSET
    delivery_option_id: str | Unset = UNSET
    delivery_options: list[ServiceAWSMarketplaceDeliveryOption] | Unset = UNSET
    drift: list[ServiceAWSMarketplaceDrift] | Unset = UNSET
    expected_fulfillment_url: str | Unset = UNSET
    expected_launch_url: str | Unset = UNSET
    latest_change_set: AppAppAWSMarketplaceChangeSet | Unset = UNSET
    latest_package: ServiceAWSMarketplaceListingPackage | Unset = UNSET
    listing_configured: bool | Unset = UNSET
    live_error: str | Unset = UNSET
    managed_listing: AppAppAWSMarketplaceListing | Unset = UNSET
    product_title: str | Unset = UNSET
    saas_product_id: str | Unset = UNSET
    seller_cloud_connection_id: str | Unset = UNSET
    seller_connection_message: str | Unset = UNSET
    seller_connection_status: str | Unset = UNSET
    status: str | Unset = UNSET
    status_description: str | Unset = UNSET
    visibility: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_config_id = self.app_config_id

        auto_publish_templates = self.auto_publish_templates

        checked_at = self.checked_at

        container_product_id = self.container_product_id

        delivery_option_id = self.delivery_option_id

        delivery_options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.delivery_options, Unset):
            delivery_options = []
            for delivery_options_item_data in self.delivery_options:
                delivery_options_item = delivery_options_item_data.to_dict()
                delivery_options.append(delivery_options_item)

        drift: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.drift, Unset):
            drift = []
            for drift_item_data in self.drift:
                drift_item = drift_item_data.to_dict()
                drift.append(drift_item)

        expected_fulfillment_url = self.expected_fulfillment_url

        expected_launch_url = self.expected_launch_url

        latest_change_set: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest_change_set, Unset):
            latest_change_set = self.latest_change_set.to_dict()

        latest_package: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest_package, Unset):
            latest_package = self.latest_package.to_dict()

        listing_configured = self.listing_configured

        live_error = self.live_error

        managed_listing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.managed_listing, Unset):
            managed_listing = self.managed_listing.to_dict()

        product_title = self.product_title

        saas_product_id = self.saas_product_id

        seller_cloud_connection_id = self.seller_cloud_connection_id

        seller_connection_message = self.seller_connection_message

        seller_connection_status = self.seller_connection_status

        status = self.status

        status_description = self.status_description

        visibility = self.visibility

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if auto_publish_templates is not UNSET:
            field_dict["auto_publish_templates"] = auto_publish_templates
        if checked_at is not UNSET:
            field_dict["checked_at"] = checked_at
        if container_product_id is not UNSET:
            field_dict["container_product_id"] = container_product_id
        if delivery_option_id is not UNSET:
            field_dict["delivery_option_id"] = delivery_option_id
        if delivery_options is not UNSET:
            field_dict["delivery_options"] = delivery_options
        if drift is not UNSET:
            field_dict["drift"] = drift
        if expected_fulfillment_url is not UNSET:
            field_dict["expected_fulfillment_url"] = expected_fulfillment_url
        if expected_launch_url is not UNSET:
            field_dict["expected_launch_url"] = expected_launch_url
        if latest_change_set is not UNSET:
            field_dict["latest_change_set"] = latest_change_set
        if latest_package is not UNSET:
            field_dict["latest_package"] = latest_package
        if listing_configured is not UNSET:
            field_dict["listing_configured"] = listing_configured
        if live_error is not UNSET:
            field_dict["live_error"] = live_error
        if managed_listing is not UNSET:
            field_dict["managed_listing"] = managed_listing
        if product_title is not UNSET:
            field_dict["product_title"] = product_title
        if saas_product_id is not UNSET:
            field_dict["saas_product_id"] = saas_product_id
        if seller_cloud_connection_id is not UNSET:
            field_dict["seller_cloud_connection_id"] = seller_cloud_connection_id
        if seller_connection_message is not UNSET:
            field_dict["seller_connection_message"] = seller_connection_message
        if seller_connection_status is not UNSET:
            field_dict["seller_connection_status"] = seller_connection_status
        if status is not UNSET:
            field_dict["status"] = status
        if status_description is not UNSET:
            field_dict["status_description"] = status_description
        if visibility is not UNSET:
            field_dict["visibility"] = visibility

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_app_aws_marketplace_change_set import AppAppAWSMarketplaceChangeSet  # noqa: PLC0415
        from ..models.app_app_aws_marketplace_listing import AppAppAWSMarketplaceListing  # noqa: PLC0415
        from ..models.service_aws_marketplace_delivery_option import ServiceAWSMarketplaceDeliveryOption  # noqa: PLC0415
        from ..models.service_aws_marketplace_drift import ServiceAWSMarketplaceDrift  # noqa: PLC0415
        from ..models.service_aws_marketplace_listing_package import ServiceAWSMarketplaceListingPackage  # noqa: PLC0415

        d = dict(src_dict)
        app_config_id = d.pop("app_config_id", UNSET)

        auto_publish_templates = d.pop("auto_publish_templates", UNSET)

        checked_at = d.pop("checked_at", UNSET)

        container_product_id = d.pop("container_product_id", UNSET)

        delivery_option_id = d.pop("delivery_option_id", UNSET)

        _delivery_options = d.pop("delivery_options", UNSET)
        delivery_options: list[ServiceAWSMarketplaceDeliveryOption] | Unset = UNSET
        if _delivery_options is not UNSET:
            delivery_options = []
            for delivery_options_item_data in _delivery_options:
                delivery_options_item = ServiceAWSMarketplaceDeliveryOption.from_dict(delivery_options_item_data)

                delivery_options.append(delivery_options_item)

        _drift = d.pop("drift", UNSET)
        drift: list[ServiceAWSMarketplaceDrift] | Unset = UNSET
        if _drift is not UNSET:
            drift = []
            for drift_item_data in _drift:
                drift_item = ServiceAWSMarketplaceDrift.from_dict(drift_item_data)

                drift.append(drift_item)

        expected_fulfillment_url = d.pop("expected_fulfillment_url", UNSET)

        expected_launch_url = d.pop("expected_launch_url", UNSET)

        _latest_change_set = d.pop("latest_change_set", UNSET)
        latest_change_set: AppAppAWSMarketplaceChangeSet | Unset
        if isinstance(_latest_change_set, Unset):
            latest_change_set = UNSET
        else:
            latest_change_set = AppAppAWSMarketplaceChangeSet.from_dict(_latest_change_set)

        _latest_package = d.pop("latest_package", UNSET)
        latest_package: ServiceAWSMarketplaceListingPackage | Unset
        if isinstance(_latest_package, Unset):
            latest_package = UNSET
        else:
            latest_package = ServiceAWSMarketplaceListingPackage.from_dict(_latest_package)

        listing_configured = d.pop("listing_configured", UNSET)

        live_error = d.pop("live_error", UNSET)

        _managed_listing = d.pop("managed_listing", UNSET)
        managed_listing: AppAppAWSMarketplaceListing | Unset
        if isinstance(_managed_listing, Unset):
            managed_listing = UNSET
        else:
            managed_listing = AppAppAWSMarketplaceListing.from_dict(_managed_listing)

        product_title = d.pop("product_title", UNSET)

        saas_product_id = d.pop("saas_product_id", UNSET)

        seller_cloud_connection_id = d.pop("seller_cloud_connection_id", UNSET)

        seller_connection_message = d.pop("seller_connection_message", UNSET)

        seller_connection_status = d.pop("seller_connection_status", UNSET)

        status = d.pop("status", UNSET)

        status_description = d.pop("status_description", UNSET)

        visibility = d.pop("visibility", UNSET)

        service_aws_marketplace_listing = cls(
            app_config_id=app_config_id,
            auto_publish_templates=auto_publish_templates,
            checked_at=checked_at,
            container_product_id=container_product_id,
            delivery_option_id=delivery_option_id,
            delivery_options=delivery_options,
            drift=drift,
            expected_fulfillment_url=expected_fulfillment_url,
            expected_launch_url=expected_launch_url,
            latest_change_set=latest_change_set,
            latest_package=latest_package,
            listing_configured=listing_configured,
            live_error=live_error,
            managed_listing=managed_listing,
            product_title=product_title,
            saas_product_id=saas_product_id,
            seller_cloud_connection_id=seller_cloud_connection_id,
            seller_connection_message=seller_connection_message,
            seller_connection_status=seller_connection_status,
            status=status,
            status_description=status_description,
            visibility=visibility,
        )

        service_aws_marketplace_listing.additional_properties = d
        return service_aws_marketplace_listing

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
