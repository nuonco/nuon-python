from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_org_invite_status import AppOrgInviteStatus
from ..models.app_role_type import AppRoleType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_composite_status import AppCompositeStatus
    from ..models.app_org_invite_binding import AppOrgInviteBinding


T = TypeVar("T", bound="AppOrgInvite")


@_attrs_define
class AppOrgInvite:
    """
    Attributes:
        bindings (list[AppOrgInviteBinding] | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        email (str | Unset):
        id (str | Unset):
        org_id (str | Unset): parent relationship
        role_type (AppRoleType | Unset):
        status (AppOrgInviteStatus | Unset):
        status_v2 (AppCompositeStatus | Unset):
        updated_at (str | Unset):
    """

    bindings: list[AppOrgInviteBinding] | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    email: str | Unset = UNSET
    id: str | Unset = UNSET
    org_id: str | Unset = UNSET
    role_type: AppRoleType | Unset = UNSET
    status: AppOrgInviteStatus | Unset = UNSET
    status_v2: AppCompositeStatus | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bindings, Unset):
            bindings = []
            for bindings_item_data in self.bindings:
                bindings_item = bindings_item_data.to_dict()
                bindings.append(bindings_item)

        created_at = self.created_at

        created_by_id = self.created_by_id

        email = self.email

        id = self.id

        org_id = self.org_id

        role_type: str | Unset = UNSET
        if not isinstance(self.role_type, Unset):
            role_type = self.role_type.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        status_v2: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status_v2, Unset):
            status_v2 = self.status_v2.to_dict()

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bindings is not UNSET:
            field_dict["bindings"] = bindings
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if email is not UNSET:
            field_dict["email"] = email
        if id is not UNSET:
            field_dict["id"] = id
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if role_type is not UNSET:
            field_dict["role_type"] = role_type
        if status is not UNSET:
            field_dict["status"] = status
        if status_v2 is not UNSET:
            field_dict["status_v2"] = status_v2
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_composite_status import AppCompositeStatus  # noqa: PLC0415
        from ..models.app_org_invite_binding import AppOrgInviteBinding  # noqa: PLC0415

        d = dict(src_dict)
        _bindings = d.pop("bindings", UNSET)
        bindings: list[AppOrgInviteBinding] | Unset = UNSET
        if _bindings is not UNSET:
            bindings = []
            for bindings_item_data in _bindings:
                bindings_item = AppOrgInviteBinding.from_dict(bindings_item_data)

                bindings.append(bindings_item)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        email = d.pop("email", UNSET)

        id = d.pop("id", UNSET)

        org_id = d.pop("org_id", UNSET)

        _role_type = d.pop("role_type", UNSET)
        role_type: AppRoleType | Unset
        if isinstance(_role_type, Unset):
            role_type = UNSET
        else:
            role_type = AppRoleType(_role_type)

        _status = d.pop("status", UNSET)
        status: AppOrgInviteStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AppOrgInviteStatus(_status)

        _status_v2 = d.pop("status_v2", UNSET)
        status_v2: AppCompositeStatus | Unset
        if isinstance(_status_v2, Unset):
            status_v2 = UNSET
        else:
            status_v2 = AppCompositeStatus.from_dict(_status_v2)

        updated_at = d.pop("updated_at", UNSET)

        app_org_invite = cls(
            bindings=bindings,
            created_at=created_at,
            created_by_id=created_by_id,
            email=email,
            id=id,
            org_id=org_id,
            role_type=role_type,
            status=status,
            status_v2=status_v2,
            updated_at=updated_at,
        )

        app_org_invite.additional_properties = d
        return app_org_invite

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
