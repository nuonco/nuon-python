from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_app_aws_marketplace_template_revision import AppAppAWSMarketplaceTemplateRevision
    from ..models.app_install_aws_marketplace_template import AppInstallAWSMarketplaceTemplate


T = TypeVar("T", bound="ServiceAWSMarketplaceInstallTemplate")


@_attrs_define
class ServiceAWSMarketplaceInstallTemplate:
    """
    Attributes:
        current (AppAppAWSMarketplaceTemplateRevision | Unset):
        latest (AppAppAWSMarketplaceTemplateRevision | Unset):
        reported (AppInstallAWSMarketplaceTemplate | Unset):
        up_to_date (bool | Unset):
        update_url (str | Unset):
    """

    current: AppAppAWSMarketplaceTemplateRevision | Unset = UNSET
    latest: AppAppAWSMarketplaceTemplateRevision | Unset = UNSET
    reported: AppInstallAWSMarketplaceTemplate | Unset = UNSET
    up_to_date: bool | Unset = UNSET
    update_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        current: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current, Unset):
            current = self.current.to_dict()

        latest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest, Unset):
            latest = self.latest.to_dict()

        reported: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reported, Unset):
            reported = self.reported.to_dict()

        up_to_date = self.up_to_date

        update_url = self.update_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if current is not UNSET:
            field_dict["current"] = current
        if latest is not UNSET:
            field_dict["latest"] = latest
        if reported is not UNSET:
            field_dict["reported"] = reported
        if up_to_date is not UNSET:
            field_dict["up_to_date"] = up_to_date
        if update_url is not UNSET:
            field_dict["update_url"] = update_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_app_aws_marketplace_template_revision import AppAppAWSMarketplaceTemplateRevision  # noqa: PLC0415
        from ..models.app_install_aws_marketplace_template import AppInstallAWSMarketplaceTemplate  # noqa: PLC0415

        d = dict(src_dict)
        _current = d.pop("current", UNSET)
        current: AppAppAWSMarketplaceTemplateRevision | Unset
        if isinstance(_current, Unset):
            current = UNSET
        else:
            current = AppAppAWSMarketplaceTemplateRevision.from_dict(_current)

        _latest = d.pop("latest", UNSET)
        latest: AppAppAWSMarketplaceTemplateRevision | Unset
        if isinstance(_latest, Unset):
            latest = UNSET
        else:
            latest = AppAppAWSMarketplaceTemplateRevision.from_dict(_latest)

        _reported = d.pop("reported", UNSET)
        reported: AppInstallAWSMarketplaceTemplate | Unset
        if isinstance(_reported, Unset):
            reported = UNSET
        else:
            reported = AppInstallAWSMarketplaceTemplate.from_dict(_reported)

        up_to_date = d.pop("up_to_date", UNSET)

        update_url = d.pop("update_url", UNSET)

        service_aws_marketplace_install_template = cls(
            current=current,
            latest=latest,
            reported=reported,
            up_to_date=up_to_date,
            update_url=update_url,
        )

        service_aws_marketplace_install_template.additional_properties = d
        return service_aws_marketplace_install_template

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
