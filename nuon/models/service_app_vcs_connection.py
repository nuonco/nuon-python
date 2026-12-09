from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAppVCSConnection")


@_attrs_define
class ServiceAppVCSConnection:
    """
    Attributes:
        github_account_name (str | Unset):
        id (str | Unset):
        status (str | Unset):
    """

    github_account_name: str | Unset = UNSET
    id: str | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        github_account_name = self.github_account_name

        id = self.id

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if github_account_name is not UNSET:
            field_dict["github_account_name"] = github_account_name
        if id is not UNSET:
            field_dict["id"] = id
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        github_account_name = d.pop("github_account_name", UNSET)

        id = d.pop("id", UNSET)

        status = d.pop("status", UNSET)

        service_app_vcs_connection = cls(
            github_account_name=github_account_name,
            id=id,
            status=status,
        )

        service_app_vcs_connection.additional_properties = d
        return service_app_vcs_connection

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
