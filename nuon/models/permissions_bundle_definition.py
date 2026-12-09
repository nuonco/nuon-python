from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permissions_bundle_id import PermissionsBundleID
from ..models.permissions_resource_kind import PermissionsResourceKind
from ..types import UNSET, Unset

T = TypeVar("T", bound="PermissionsBundleDefinition")


@_attrs_define
class PermissionsBundleDefinition:
    """
    Attributes:
        description (str | Unset):
        id (PermissionsBundleID | Unset):
        members (list[str] | Unset):
        scopes (list[PermissionsResourceKind] | Unset): Every member must support every advertised binding scope.
        title (str | Unset):
    """

    description: str | Unset = UNSET
    id: PermissionsBundleID | Unset = UNSET
    members: list[str] | Unset = UNSET
    scopes: list[PermissionsResourceKind] | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = self.id.value

        members: list[str] | Unset = UNSET
        if not isinstance(self.members, Unset):
            members = self.members

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = []
            for scopes_item_data in self.scopes:
                scopes_item = scopes_item_data.value
                scopes.append(scopes_item)

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if id is not UNSET:
            field_dict["id"] = id
        if members is not UNSET:
            field_dict["members"] = members
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        description = d.pop("description", UNSET)

        _id = d.pop("id", UNSET)
        id: PermissionsBundleID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = PermissionsBundleID(_id)

        members = cast(list[str], d.pop("members", UNSET))

        _scopes = d.pop("scopes", UNSET)
        scopes: list[PermissionsResourceKind] | Unset = UNSET
        if _scopes is not UNSET:
            scopes = []
            for scopes_item_data in _scopes:
                scopes_item = PermissionsResourceKind(scopes_item_data)

                scopes.append(scopes_item)

        title = d.pop("title", UNSET)

        permissions_bundle_definition = cls(
            description=description,
            id=id,
            members=members,
            scopes=scopes,
            title=title,
        )

        permissions_bundle_definition.additional_properties = d
        return permissions_bundle_definition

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
