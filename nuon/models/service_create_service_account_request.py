from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_binding_assignment import AccountBindingAssignment


T = TypeVar("T", bound="ServiceCreateServiceAccountRequest")


@_attrs_define
class ServiceCreateServiceAccountRequest:
    """
    Attributes:
        name (str): Name is a human-friendly label for the service account.
        bindings (list[AccountBindingAssignment] | Unset):
        role (None | str | Unset): Role must be one of the service account roles returned by GET /v1/roles.
    """

    name: str
    bindings: list[AccountBindingAssignment] | Unset = UNSET
    role: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bindings, Unset):
            bindings = []
            for bindings_item_data in self.bindings:
                bindings_item = bindings_item_data.to_dict()
                bindings.append(bindings_item)

        role: None | str | Unset
        if isinstance(self.role, Unset):
            role = UNSET
        else:
            role = self.role

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "name": name,
            }
        )
        if bindings is not UNSET:
            field_dict["bindings"] = bindings
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_binding_assignment import AccountBindingAssignment  # noqa: PLC0415

        d = dict(src_dict)
        name = d.pop("name")

        _bindings = d.pop("bindings", UNSET)
        bindings: list[AccountBindingAssignment] | Unset = UNSET
        if _bindings is not UNSET:
            bindings = []
            for bindings_item_data in _bindings:
                bindings_item = AccountBindingAssignment.from_dict(bindings_item_data)

                bindings.append(bindings_item)

        def _parse_role(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        role = _parse_role(d.pop("role", UNSET))

        service_create_service_account_request = cls(
            name=name,
            bindings=bindings,
            role=role,
        )

        service_create_service_account_request.additional_properties = d
        return service_create_service_account_request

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
