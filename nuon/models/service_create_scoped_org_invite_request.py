from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.app_org_invite_binding import AppOrgInviteBinding


T = TypeVar("T", bound="ServiceCreateScopedOrgInviteRequest")


@_attrs_define
class ServiceCreateScopedOrgInviteRequest:
    """
    Attributes:
        bindings (list[AppOrgInviteBinding]):
        email (str):
    """

    bindings: list[AppOrgInviteBinding]
    email: str
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bindings = []
        for bindings_item_data in self.bindings:
            bindings_item = bindings_item_data.to_dict()
            bindings.append(bindings_item)

        email = self.email

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "bindings": bindings,
                "email": email,
            }
        )

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_org_invite_binding import AppOrgInviteBinding  # noqa: PLC0415

        d = dict(src_dict)
        bindings = []
        _bindings = d.pop("bindings")
        for bindings_item_data in _bindings:
            bindings_item = AppOrgInviteBinding.from_dict(bindings_item_data)

            bindings.append(bindings_item)

        email = d.pop("email")

        service_create_scoped_org_invite_request = cls(
            bindings=bindings,
            email=email,
        )

        service_create_scoped_org_invite_request.additional_properties = d
        return service_create_scoped_org_invite_request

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
