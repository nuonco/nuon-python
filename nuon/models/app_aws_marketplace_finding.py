from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppAWSMarketplaceFinding")


@_attrs_define
class AppAWSMarketplaceFinding:
    """
    Attributes:
        code (str | Unset):
        logical_ids (list[str] | Unset):
        message (str | Unset):
    """

    code: str | Unset = UNSET
    logical_ids: list[str] | Unset = UNSET
    message: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code = self.code

        logical_ids: list[str] | Unset = UNSET
        if not isinstance(self.logical_ids, Unset):
            logical_ids = self.logical_ids

        message = self.message

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if logical_ids is not UNSET:
            field_dict["logical_ids"] = logical_ids
        if message is not UNSET:
            field_dict["message"] = message

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        code = d.pop("code", UNSET)

        logical_ids = cast(list[str], d.pop("logical_ids", UNSET))

        message = d.pop("message", UNSET)

        app_aws_marketplace_finding = cls(
            code=code,
            logical_ids=logical_ids,
            message=message,
        )

        app_aws_marketplace_finding.additional_properties = d
        return app_aws_marketplace_finding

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
