from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permissions_binding_scope import PermissionsBindingScope


T = TypeVar("T", bound="AccountAccessAssignment")


@_attrs_define
class AccountAccessAssignment:
    """
    Attributes:
        binding_id (str | Unset):
        role_id (str | Unset):
        scope (PermissionsBindingScope | Unset):
    """

    binding_id: str | Unset = UNSET
    role_id: str | Unset = UNSET
    scope: PermissionsBindingScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        binding_id = self.binding_id

        role_id = self.role_id

        scope: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if binding_id is not UNSET:
            field_dict["binding_id"] = binding_id
        if role_id is not UNSET:
            field_dict["role_id"] = role_id
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permissions_binding_scope import PermissionsBindingScope  # noqa: PLC0415

        d = dict(src_dict)
        binding_id = d.pop("binding_id", UNSET)

        role_id = d.pop("role_id", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: PermissionsBindingScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = PermissionsBindingScope.from_dict(_scope)

        account_access_assignment = cls(
            binding_id=binding_id,
            role_id=role_id,
            scope=scope,
        )

        account_access_assignment.additional_properties = d
        return account_access_assignment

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
