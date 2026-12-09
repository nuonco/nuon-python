from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permissions_operation_id import PermissionsOperationID
from ..models.permissions_resource_kind import PermissionsResourceKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authz_role_permission_details import AuthzRolePermissionDetails
    from ..models.authz_role_presentation import AuthzRolePresentation


T = TypeVar("T", bound="AuthzRoleAssignmentMetadata")


@_attrs_define
class AuthzRoleAssignmentMetadata:
    """
    Attributes:
        catalog_revision (str | Unset):
        eligibility_basis (str | Unset):
        eligible (bool | Unset):
        management_authorization_required (bool | Unset):
        operations (list[PermissionsOperationID] | Unset):
        permission_details (AuthzRolePermissionDetails | Unset):
        presentation (AuthzRolePresentation | Unset):
        reason (str | Unset):
        supported_scopes (list[PermissionsResourceKind] | Unset):
        warnings (list[str] | Unset):
    """

    catalog_revision: str | Unset = UNSET
    eligibility_basis: str | Unset = UNSET
    eligible: bool | Unset = UNSET
    management_authorization_required: bool | Unset = UNSET
    operations: list[PermissionsOperationID] | Unset = UNSET
    permission_details: AuthzRolePermissionDetails | Unset = UNSET
    presentation: AuthzRolePresentation | Unset = UNSET
    reason: str | Unset = UNSET
    supported_scopes: list[PermissionsResourceKind] | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        catalog_revision = self.catalog_revision

        eligibility_basis = self.eligibility_basis

        eligible = self.eligible

        management_authorization_required = self.management_authorization_required

        operations: list[str] | Unset = UNSET
        if not isinstance(self.operations, Unset):
            operations = []
            for operations_item_data in self.operations:
                operations_item = operations_item_data.value
                operations.append(operations_item)

        permission_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.permission_details, Unset):
            permission_details = self.permission_details.to_dict()

        presentation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.presentation, Unset):
            presentation = self.presentation.to_dict()

        reason = self.reason

        supported_scopes: list[str] | Unset = UNSET
        if not isinstance(self.supported_scopes, Unset):
            supported_scopes = []
            for supported_scopes_item_data in self.supported_scopes:
                supported_scopes_item = supported_scopes_item_data.value
                supported_scopes.append(supported_scopes_item)

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if catalog_revision is not UNSET:
            field_dict["catalog_revision"] = catalog_revision
        if eligibility_basis is not UNSET:
            field_dict["eligibility_basis"] = eligibility_basis
        if eligible is not UNSET:
            field_dict["eligible"] = eligible
        if management_authorization_required is not UNSET:
            field_dict["management_authorization_required"] = management_authorization_required
        if operations is not UNSET:
            field_dict["operations"] = operations
        if permission_details is not UNSET:
            field_dict["permission_details"] = permission_details
        if presentation is not UNSET:
            field_dict["presentation"] = presentation
        if reason is not UNSET:
            field_dict["reason"] = reason
        if supported_scopes is not UNSET:
            field_dict["supported_scopes"] = supported_scopes
        if warnings is not UNSET:
            field_dict["warnings"] = warnings

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authz_role_permission_details import AuthzRolePermissionDetails  # noqa: PLC0415
        from ..models.authz_role_presentation import AuthzRolePresentation  # noqa: PLC0415

        d = dict(src_dict)
        catalog_revision = d.pop("catalog_revision", UNSET)

        eligibility_basis = d.pop("eligibility_basis", UNSET)

        eligible = d.pop("eligible", UNSET)

        management_authorization_required = d.pop("management_authorization_required", UNSET)

        _operations = d.pop("operations", UNSET)
        operations: list[PermissionsOperationID] | Unset = UNSET
        if _operations is not UNSET:
            operations = []
            for operations_item_data in _operations:
                operations_item = PermissionsOperationID(operations_item_data)

                operations.append(operations_item)

        _permission_details = d.pop("permission_details", UNSET)
        permission_details: AuthzRolePermissionDetails | Unset
        if isinstance(_permission_details, Unset):
            permission_details = UNSET
        else:
            permission_details = AuthzRolePermissionDetails.from_dict(_permission_details)

        _presentation = d.pop("presentation", UNSET)
        presentation: AuthzRolePresentation | Unset
        if isinstance(_presentation, Unset):
            presentation = UNSET
        else:
            presentation = AuthzRolePresentation.from_dict(_presentation)

        reason = d.pop("reason", UNSET)

        _supported_scopes = d.pop("supported_scopes", UNSET)
        supported_scopes: list[PermissionsResourceKind] | Unset = UNSET
        if _supported_scopes is not UNSET:
            supported_scopes = []
            for supported_scopes_item_data in _supported_scopes:
                supported_scopes_item = PermissionsResourceKind(supported_scopes_item_data)

                supported_scopes.append(supported_scopes_item)

        warnings = cast(list[str], d.pop("warnings", UNSET))

        authz_role_assignment_metadata = cls(
            catalog_revision=catalog_revision,
            eligibility_basis=eligibility_basis,
            eligible=eligible,
            management_authorization_required=management_authorization_required,
            operations=operations,
            permission_details=permission_details,
            presentation=presentation,
            reason=reason,
            supported_scopes=supported_scopes,
            warnings=warnings,
        )

        authz_role_assignment_metadata.additional_properties = d
        return authz_role_assignment_metadata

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
