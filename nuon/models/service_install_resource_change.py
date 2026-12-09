from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceInstallResourceChange")


@_attrs_define
class ServiceInstallResourceChange:
    """
    Attributes:
        masked (bool | Unset):
        name (str | Unset):
        new (Any | Unset):
        new_present (bool | Unset):
        old (Any | Unset):
        old_present (bool | Unset):
        source_component_id (str | Unset):
        source_deploy_id (str | Unset):
    """

    masked: bool | Unset = UNSET
    name: str | Unset = UNSET
    new: Any | Unset = UNSET
    new_present: bool | Unset = UNSET
    old: Any | Unset = UNSET
    old_present: bool | Unset = UNSET
    source_component_id: str | Unset = UNSET
    source_deploy_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        masked = self.masked

        name = self.name

        new = self.new

        new_present = self.new_present

        old = self.old

        old_present = self.old_present

        source_component_id = self.source_component_id

        source_deploy_id = self.source_deploy_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if masked is not UNSET:
            field_dict["masked"] = masked
        if name is not UNSET:
            field_dict["name"] = name
        if new is not UNSET:
            field_dict["new"] = new
        if new_present is not UNSET:
            field_dict["new_present"] = new_present
        if old is not UNSET:
            field_dict["old"] = old
        if old_present is not UNSET:
            field_dict["old_present"] = old_present
        if source_component_id is not UNSET:
            field_dict["source_component_id"] = source_component_id
        if source_deploy_id is not UNSET:
            field_dict["source_deploy_id"] = source_deploy_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        masked = d.pop("masked", UNSET)

        name = d.pop("name", UNSET)

        new = d.pop("new", UNSET)

        new_present = d.pop("new_present", UNSET)

        old = d.pop("old", UNSET)

        old_present = d.pop("old_present", UNSET)

        source_component_id = d.pop("source_component_id", UNSET)

        source_deploy_id = d.pop("source_deploy_id", UNSET)

        service_install_resource_change = cls(
            masked=masked,
            name=name,
            new=new,
            new_present=new_present,
            old=old,
            old_present=old_present,
            source_component_id=source_component_id,
            source_deploy_id=source_deploy_id,
        )

        service_install_resource_change.additional_properties = d
        return service_install_resource_change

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
