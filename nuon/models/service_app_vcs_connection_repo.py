from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAppVCSConnectionRepo")


@_attrs_define
class ServiceAppVCSConnectionRepo:
    """
    Attributes:
        default_branch (str | Unset):
        full_name (str | Unset):
        name (str | Unset):
        private (bool | Unset):
    """

    default_branch: str | Unset = UNSET
    full_name: str | Unset = UNSET
    name: str | Unset = UNSET
    private: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        default_branch = self.default_branch

        full_name = self.full_name

        name = self.name

        private = self.private

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if default_branch is not UNSET:
            field_dict["default_branch"] = default_branch
        if full_name is not UNSET:
            field_dict["full_name"] = full_name
        if name is not UNSET:
            field_dict["name"] = name
        if private is not UNSET:
            field_dict["private"] = private

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        default_branch = d.pop("default_branch", UNSET)

        full_name = d.pop("full_name", UNSET)

        name = d.pop("name", UNSET)

        private = d.pop("private", UNSET)

        service_app_vcs_connection_repo = cls(
            default_branch=default_branch,
            full_name=full_name,
            name=name,
            private=private,
        )

        service_app_vcs_connection_repo.additional_properties = d
        return service_app_vcs_connection_repo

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
