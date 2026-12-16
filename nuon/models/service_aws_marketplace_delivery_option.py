from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAWSMarketplaceDeliveryOption")


@_attrs_define
class ServiceAWSMarketplaceDeliveryOption:
    """
    Attributes:
        fulfillment_url (str | Unset):
        id (str | Unset):
        launch_url (str | Unset):
        quick_launch (bool | Unset):
        template_url (str | Unset):
        title (str | Unset):
        visibility (str | Unset):
    """

    fulfillment_url: str | Unset = UNSET
    id: str | Unset = UNSET
    launch_url: str | Unset = UNSET
    quick_launch: bool | Unset = UNSET
    template_url: str | Unset = UNSET
    title: str | Unset = UNSET
    visibility: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        fulfillment_url = self.fulfillment_url

        id = self.id

        launch_url = self.launch_url

        quick_launch = self.quick_launch

        template_url = self.template_url

        title = self.title

        visibility = self.visibility

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if fulfillment_url is not UNSET:
            field_dict["fulfillment_url"] = fulfillment_url
        if id is not UNSET:
            field_dict["id"] = id
        if launch_url is not UNSET:
            field_dict["launch_url"] = launch_url
        if quick_launch is not UNSET:
            field_dict["quick_launch"] = quick_launch
        if template_url is not UNSET:
            field_dict["template_url"] = template_url
        if title is not UNSET:
            field_dict["title"] = title
        if visibility is not UNSET:
            field_dict["visibility"] = visibility

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        fulfillment_url = d.pop("fulfillment_url", UNSET)

        id = d.pop("id", UNSET)

        launch_url = d.pop("launch_url", UNSET)

        quick_launch = d.pop("quick_launch", UNSET)

        template_url = d.pop("template_url", UNSET)

        title = d.pop("title", UNSET)

        visibility = d.pop("visibility", UNSET)

        service_aws_marketplace_delivery_option = cls(
            fulfillment_url=fulfillment_url,
            id=id,
            launch_url=launch_url,
            quick_launch=quick_launch,
            template_url=template_url,
            title=title,
            visibility=visibility,
        )

        service_aws_marketplace_delivery_option.additional_properties = d
        return service_aws_marketplace_delivery_option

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
