from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppAppAWSMarketplaceListing")


@_attrs_define
class AppAppAWSMarketplaceListing:
    """
    Attributes:
        app_id (str | Unset):
        applied_allowlist (list[str] | Unset): AppliedAllowlist is the product allowlist last submitted. AWS adds its
            own
            accounts to the product targeting, so only these accounts are compared.
        applied_eula (str | Unset):
        applied_logo_url (str | Unset): AppliedLogoURL and AppliedEULA are the values last submitted. AWS copies
            logos and custom EULAs into its own storage, so drift is checked against
            these instead of the live URLs.
        create_change_set_id (str | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        id (str | Unset):
        offer_id (str | Unset):
        org_id (str | Unset):
        public_delivery_option_id (str | Unset):
        publish_requested (bool | Unset):
        quick_launch_delivery_option_id (str | Unset):
        saas_product_id (str | Unset):
        status (str | Unset):
        status_description (str | Unset):
        updated_at (str | Unset):
    """

    app_id: str | Unset = UNSET
    applied_allowlist: list[str] | Unset = UNSET
    applied_eula: str | Unset = UNSET
    applied_logo_url: str | Unset = UNSET
    create_change_set_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    id: str | Unset = UNSET
    offer_id: str | Unset = UNSET
    org_id: str | Unset = UNSET
    public_delivery_option_id: str | Unset = UNSET
    publish_requested: bool | Unset = UNSET
    quick_launch_delivery_option_id: str | Unset = UNSET
    saas_product_id: str | Unset = UNSET
    status: str | Unset = UNSET
    status_description: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        applied_allowlist: list[str] | Unset = UNSET
        if not isinstance(self.applied_allowlist, Unset):
            applied_allowlist = self.applied_allowlist

        applied_eula = self.applied_eula

        applied_logo_url = self.applied_logo_url

        create_change_set_id = self.create_change_set_id

        created_at = self.created_at

        created_by_id = self.created_by_id

        id = self.id

        offer_id = self.offer_id

        org_id = self.org_id

        public_delivery_option_id = self.public_delivery_option_id

        publish_requested = self.publish_requested

        quick_launch_delivery_option_id = self.quick_launch_delivery_option_id

        saas_product_id = self.saas_product_id

        status = self.status

        status_description = self.status_description

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if applied_allowlist is not UNSET:
            field_dict["applied_allowlist"] = applied_allowlist
        if applied_eula is not UNSET:
            field_dict["applied_eula"] = applied_eula
        if applied_logo_url is not UNSET:
            field_dict["applied_logo_url"] = applied_logo_url
        if create_change_set_id is not UNSET:
            field_dict["create_change_set_id"] = create_change_set_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if id is not UNSET:
            field_dict["id"] = id
        if offer_id is not UNSET:
            field_dict["offer_id"] = offer_id
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if public_delivery_option_id is not UNSET:
            field_dict["public_delivery_option_id"] = public_delivery_option_id
        if publish_requested is not UNSET:
            field_dict["publish_requested"] = publish_requested
        if quick_launch_delivery_option_id is not UNSET:
            field_dict["quick_launch_delivery_option_id"] = quick_launch_delivery_option_id
        if saas_product_id is not UNSET:
            field_dict["saas_product_id"] = saas_product_id
        if status is not UNSET:
            field_dict["status"] = status
        if status_description is not UNSET:
            field_dict["status_description"] = status_description
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("app_id", UNSET)

        applied_allowlist = cast(list[str], d.pop("applied_allowlist", UNSET))

        applied_eula = d.pop("applied_eula", UNSET)

        applied_logo_url = d.pop("applied_logo_url", UNSET)

        create_change_set_id = d.pop("create_change_set_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        id = d.pop("id", UNSET)

        offer_id = d.pop("offer_id", UNSET)

        org_id = d.pop("org_id", UNSET)

        public_delivery_option_id = d.pop("public_delivery_option_id", UNSET)

        publish_requested = d.pop("publish_requested", UNSET)

        quick_launch_delivery_option_id = d.pop("quick_launch_delivery_option_id", UNSET)

        saas_product_id = d.pop("saas_product_id", UNSET)

        status = d.pop("status", UNSET)

        status_description = d.pop("status_description", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        app_app_aws_marketplace_listing = cls(
            app_id=app_id,
            applied_allowlist=applied_allowlist,
            applied_eula=applied_eula,
            applied_logo_url=applied_logo_url,
            create_change_set_id=create_change_set_id,
            created_at=created_at,
            created_by_id=created_by_id,
            id=id,
            offer_id=offer_id,
            org_id=org_id,
            public_delivery_option_id=public_delivery_option_id,
            publish_requested=publish_requested,
            quick_launch_delivery_option_id=quick_launch_delivery_option_id,
            saas_product_id=saas_product_id,
            status=status,
            status_description=status_description,
            updated_at=updated_at,
        )

        app_app_aws_marketplace_listing.additional_properties = d
        return app_app_aws_marketplace_listing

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
