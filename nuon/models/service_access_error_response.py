from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permissions_operation_id import PermissionsOperationID
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAccessErrorResponse")


@_attrs_define
class ServiceAccessErrorResponse:
    """
    Attributes:
        binding_index (int | Unset):
        code (str | Unset):
        description (str | Unset):
        error (str | Unset):
        required_permission (PermissionsOperationID | Unset):
        user_error (bool | Unset):
    """

    binding_index: int | Unset = UNSET
    code: str | Unset = UNSET
    description: str | Unset = UNSET
    error: str | Unset = UNSET
    required_permission: PermissionsOperationID | Unset = UNSET
    user_error: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        binding_index = self.binding_index

        code = self.code

        description = self.description

        error = self.error

        required_permission: str | Unset = UNSET
        if not isinstance(self.required_permission, Unset):
            required_permission = self.required_permission.value

        user_error = self.user_error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if binding_index is not UNSET:
            field_dict["binding_index"] = binding_index
        if code is not UNSET:
            field_dict["code"] = code
        if description is not UNSET:
            field_dict["description"] = description
        if error is not UNSET:
            field_dict["error"] = error
        if required_permission is not UNSET:
            field_dict["required_permission"] = required_permission
        if user_error is not UNSET:
            field_dict["user_error"] = user_error

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        binding_index = d.pop("binding_index", UNSET)

        code = d.pop("code", UNSET)

        description = d.pop("description", UNSET)

        error = d.pop("error", UNSET)

        _required_permission = d.pop("required_permission", UNSET)
        required_permission: PermissionsOperationID | Unset
        if isinstance(_required_permission, Unset):
            required_permission = UNSET
        else:
            required_permission = PermissionsOperationID(_required_permission)

        user_error = d.pop("user_error", UNSET)

        service_access_error_response = cls(
            binding_index=binding_index,
            code=code,
            description=description,
            error=error,
            required_permission=required_permission,
            user_error=user_error,
        )

        service_access_error_response.additional_properties = d
        return service_access_error_response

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
