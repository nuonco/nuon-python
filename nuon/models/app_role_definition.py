from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permissions_resource_kind import PermissionsResourceKind
from ..models.roles_key import RolesKey
from ..types import UNSET, Unset

T = TypeVar("T", bound="AppRoleDefinition")


@_attrs_define
class AppRoleDefinition:
    """
    Attributes:
        created_at (str | Unset):
        created_by_id (str | Unset):
        description (str | Unset):
        id (str | Unset):
        managed (bool | Unset): Managed marks a Nuon-maintained standard definition, updated through migrations.
        org_id (str | Unset):
        permissions (list[str] | Unset):
        scopes (list[PermissionsResourceKind] | Unset):
        system_key (RolesKey | Unset):
        title (str | Unset):
        updated_at (str | Unset):
        workload_only (bool | Unset): WorkloadOnly restricts assignment to workload service accounts.
    """

    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    description: str | Unset = UNSET
    id: str | Unset = UNSET
    managed: bool | Unset = UNSET
    org_id: str | Unset = UNSET
    permissions: list[str] | Unset = UNSET
    scopes: list[PermissionsResourceKind] | Unset = UNSET
    system_key: RolesKey | Unset = UNSET
    title: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    workload_only: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        created_by_id = self.created_by_id

        description = self.description

        id = self.id

        managed = self.managed

        org_id = self.org_id

        permissions: list[str] | Unset = UNSET
        if not isinstance(self.permissions, Unset):
            permissions = self.permissions

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = []
            for scopes_item_data in self.scopes:
                scopes_item = scopes_item_data.value
                scopes.append(scopes_item)

        system_key: str | Unset = UNSET
        if not isinstance(self.system_key, Unset):
            system_key = self.system_key.value

        title = self.title

        updated_at = self.updated_at

        workload_only = self.workload_only

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if description is not UNSET:
            field_dict["description"] = description
        if id is not UNSET:
            field_dict["id"] = id
        if managed is not UNSET:
            field_dict["managed"] = managed
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if permissions is not UNSET:
            field_dict["permissions"] = permissions
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if system_key is not UNSET:
            field_dict["system_key"] = system_key
        if title is not UNSET:
            field_dict["title"] = title
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if workload_only is not UNSET:
            field_dict["workload_only"] = workload_only

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        description = d.pop("description", UNSET)

        id = d.pop("id", UNSET)

        managed = d.pop("managed", UNSET)

        org_id = d.pop("org_id", UNSET)

        permissions = cast(list[str], d.pop("permissions", UNSET))

        _scopes = d.pop("scopes", UNSET)
        scopes: list[PermissionsResourceKind] | Unset = UNSET
        if _scopes is not UNSET:
            scopes = []
            for scopes_item_data in _scopes:
                scopes_item = PermissionsResourceKind(scopes_item_data)

                scopes.append(scopes_item)

        _system_key = d.pop("system_key", UNSET)
        system_key: RolesKey | Unset
        if isinstance(_system_key, Unset):
            system_key = UNSET
        else:
            system_key = RolesKey(_system_key)

        title = d.pop("title", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        workload_only = d.pop("workload_only", UNSET)

        app_role_definition = cls(
            created_at=created_at,
            created_by_id=created_by_id,
            description=description,
            id=id,
            managed=managed,
            org_id=org_id,
            permissions=permissions,
            scopes=scopes,
            system_key=system_key,
            title=title,
            updated_at=updated_at,
            workload_only=workload_only,
        )

        app_role_definition.additional_properties = d
        return app_role_definition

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
