from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_binding_principal_type import AppBindingPrincipalType
from ..models.app_binding_source import AppBindingSource
from ..models.permissions_resource_kind import PermissionsResourceKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_role_definition import AppRoleDefinition


T = TypeVar("T", bound="AccountAccessBinding")


@_attrs_define
class AccountAccessBinding:
    """
    Attributes:
        created_at (str | Unset):
        created_by_id (str | Unset):
        editable (bool | Unset):
        id (str | Unset):
        org_id (str | Unset):
        principal_id (str | Unset):
        principal_type (AppBindingPrincipalType | Unset):
        role (AppRoleDefinition | Unset):
        role_id (str | Unset):
        scope_id (str | Unset):
        scope_kind (PermissionsResourceKind | Unset):
        scope_label (str | Unset):
        source (AppBindingSource | Unset):
        status (str | Unset):
        updated_at (str | Unset):
    """

    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    editable: bool | Unset = UNSET
    id: str | Unset = UNSET
    org_id: str | Unset = UNSET
    principal_id: str | Unset = UNSET
    principal_type: AppBindingPrincipalType | Unset = UNSET
    role: AppRoleDefinition | Unset = UNSET
    role_id: str | Unset = UNSET
    scope_id: str | Unset = UNSET
    scope_kind: PermissionsResourceKind | Unset = UNSET
    scope_label: str | Unset = UNSET
    source: AppBindingSource | Unset = UNSET
    status: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        created_by_id = self.created_by_id

        editable = self.editable

        id = self.id

        org_id = self.org_id

        principal_id = self.principal_id

        principal_type: str | Unset = UNSET
        if not isinstance(self.principal_type, Unset):
            principal_type = self.principal_type.value

        role: dict[str, Any] | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.to_dict()

        role_id = self.role_id

        scope_id = self.scope_id

        scope_kind: str | Unset = UNSET
        if not isinstance(self.scope_kind, Unset):
            scope_kind = self.scope_kind.value

        scope_label = self.scope_label

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source.value

        status = self.status

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if editable is not UNSET:
            field_dict["editable"] = editable
        if id is not UNSET:
            field_dict["id"] = id
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if principal_id is not UNSET:
            field_dict["principal_id"] = principal_id
        if principal_type is not UNSET:
            field_dict["principal_type"] = principal_type
        if role is not UNSET:
            field_dict["role"] = role
        if role_id is not UNSET:
            field_dict["role_id"] = role_id
        if scope_id is not UNSET:
            field_dict["scope_id"] = scope_id
        if scope_kind is not UNSET:
            field_dict["scope_kind"] = scope_kind
        if scope_label is not UNSET:
            field_dict["scope_label"] = scope_label
        if source is not UNSET:
            field_dict["source"] = source
        if status is not UNSET:
            field_dict["status"] = status
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_role_definition import AppRoleDefinition  # noqa: PLC0415

        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        editable = d.pop("editable", UNSET)

        id = d.pop("id", UNSET)

        org_id = d.pop("org_id", UNSET)

        principal_id = d.pop("principal_id", UNSET)

        _principal_type = d.pop("principal_type", UNSET)
        principal_type: AppBindingPrincipalType | Unset
        if isinstance(_principal_type, Unset):
            principal_type = UNSET
        else:
            principal_type = AppBindingPrincipalType(_principal_type)

        _role = d.pop("role", UNSET)
        role: AppRoleDefinition | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = AppRoleDefinition.from_dict(_role)

        role_id = d.pop("role_id", UNSET)

        scope_id = d.pop("scope_id", UNSET)

        _scope_kind = d.pop("scope_kind", UNSET)
        scope_kind: PermissionsResourceKind | Unset
        if isinstance(_scope_kind, Unset):
            scope_kind = UNSET
        else:
            scope_kind = PermissionsResourceKind(_scope_kind)

        scope_label = d.pop("scope_label", UNSET)

        _source = d.pop("source", UNSET)
        source: AppBindingSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = AppBindingSource(_source)

        status = d.pop("status", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        account_access_binding = cls(
            created_at=created_at,
            created_by_id=created_by_id,
            editable=editable,
            id=id,
            org_id=org_id,
            principal_id=principal_id,
            principal_type=principal_type,
            role=role,
            role_id=role_id,
            scope_id=scope_id,
            scope_kind=scope_kind,
            scope_label=scope_label,
            source=source,
            status=status,
            updated_at=updated_at,
        )

        account_access_binding.additional_properties = d
        return account_access_binding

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
