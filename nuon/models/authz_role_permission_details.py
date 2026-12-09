from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permissions_bundle_definition import PermissionsBundleDefinition
    from ..models.permissions_operation_definition import PermissionsOperationDefinition


T = TypeVar("T", bound="AuthzRolePermissionDetails")


@_attrs_define
class AuthzRolePermissionDetails:
    """
    Attributes:
        bundles (list[PermissionsBundleDefinition] | Unset):
        operations (list[PermissionsOperationDefinition] | Unset):
    """

    bundles: list[PermissionsBundleDefinition] | Unset = UNSET
    operations: list[PermissionsOperationDefinition] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bundles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bundles, Unset):
            bundles = []
            for bundles_item_data in self.bundles:
                bundles_item = bundles_item_data.to_dict()
                bundles.append(bundles_item)

        operations: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.to_dict()
                operations.append(operations_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bundles is not UNSET:
            field_dict["bundles"] = bundles
        if operations is not UNSET:
            field_dict["operations"] = operations

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permissions_bundle_definition import PermissionsBundleDefinition  # noqa: PLC0415
        from ..models.permissions_operation_definition import PermissionsOperationDefinition  # noqa: PLC0415

        d = dict(src_dict)
        _bundles = d.pop("bundles", UNSET)
        bundles: list[PermissionsBundleDefinition] | Unset = UNSET
        if _bundles is not UNSET:
            bundles = []
            for bundles_item_data in _bundles:
                bundles_item = PermissionsBundleDefinition.from_dict(bundles_item_data)

                bundles.append(bundles_item)

        _operations = d.pop("operations", UNSET)
        operations: list[PermissionsOperationDefinition] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = PermissionsOperationDefinition.from_dict(operations_item_data)

                operations.append(operations_item)

        authz_role_permission_details = cls(
            bundles=bundles,
            operations=operations,
        )

        authz_role_permission_details.additional_properties = d
        return authz_role_permission_details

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
