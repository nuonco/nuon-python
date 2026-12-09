from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_install_resource_change import ServiceInstallResourceChange


T = TypeVar("T", bound="ServiceInstallResourceDrift")


@_attrs_define
class ServiceInstallResourceDrift:
    """
    Attributes:
        changes (list[ServiceInstallResourceChange] | Unset):
        resource_id (str | Unset):
        state (str | Unset):
        total (int | Unset):
    """

    changes: list[ServiceInstallResourceChange] | Unset = UNSET
    resource_id: str | Unset = UNSET
    state: str | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.changes, Unset):
            changes = []
            for changes_item_data in self.changes:
                changes_item = changes_item_data.to_dict()
                changes.append(changes_item)

        resource_id = self.resource_id

        state = self.state

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if changes is not UNSET:
            field_dict["changes"] = changes
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if state is not UNSET:
            field_dict["state"] = state
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_install_resource_change import ServiceInstallResourceChange  # noqa: PLC0415

        d = dict(src_dict)
        _changes = d.pop("changes", UNSET)
        changes: list[ServiceInstallResourceChange] | Unset = UNSET
        if _changes is not UNSET:
            changes = []
            for changes_item_data in _changes:
                changes_item = ServiceInstallResourceChange.from_dict(changes_item_data)

                changes.append(changes_item)

        resource_id = d.pop("resource_id", UNSET)

        state = d.pop("state", UNSET)

        total = d.pop("total", UNSET)

        service_install_resource_drift = cls(
            changes=changes,
            resource_id=resource_id,
            state=state,
            total=total,
        )

        service_install_resource_drift.additional_properties = d
        return service_install_resource_drift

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
