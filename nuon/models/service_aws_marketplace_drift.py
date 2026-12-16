from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAWSMarketplaceDrift")


@_attrs_define
class ServiceAWSMarketplaceDrift:
    """
    Attributes:
        delivery_option_id (str | Unset):
        expected (str | Unset):
        field (str | Unset):
        live (str | Unset):
    """

    delivery_option_id: str | Unset = UNSET
    expected: str | Unset = UNSET
    field: str | Unset = UNSET
    live: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        delivery_option_id = self.delivery_option_id

        expected = self.expected

        field = self.field

        live = self.live

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if delivery_option_id is not UNSET:
            field_dict["delivery_option_id"] = delivery_option_id
        if expected is not UNSET:
            field_dict["expected"] = expected
        if field is not UNSET:
            field_dict["field"] = field
        if live is not UNSET:
            field_dict["live"] = live

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        delivery_option_id = d.pop("delivery_option_id", UNSET)

        expected = d.pop("expected", UNSET)

        field = d.pop("field", UNSET)

        live = d.pop("live", UNSET)

        service_aws_marketplace_drift = cls(
            delivery_option_id=delivery_option_id,
            expected=expected,
            field=field,
            live=live,
        )

        service_aws_marketplace_drift.additional_properties = d
        return service_aws_marketplace_drift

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
