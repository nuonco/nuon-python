from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_set_install_reconcile_freeze_request_scope import ServiceSetInstallReconcileFreezeRequestScope
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceSetInstallReconcileFreezeRequest")


@_attrs_define
class ServiceSetInstallReconcileFreezeRequest:
    """
    Attributes:
        resource_id (str):
        scope (ServiceSetInstallReconcileFreezeRequestScope):
        duration_minutes (int | Unset):
        expected_edits (int | Unset):
        expires_at (str | Unset):
        freeze_id (str | Unset):
        reason (str | Unset):
        reminder (str | Unset):
    """

    resource_id: str
    scope: ServiceSetInstallReconcileFreezeRequestScope
    duration_minutes: int | Unset = UNSET
    expected_edits: int | Unset = UNSET
    expires_at: str | Unset = UNSET
    freeze_id: str | Unset = UNSET
    reason: str | Unset = UNSET
    reminder: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resource_id = self.resource_id

        scope = self.scope.value

        duration_minutes = self.duration_minutes

        expected_edits = self.expected_edits

        expires_at = self.expires_at

        freeze_id = self.freeze_id

        reason = self.reason

        reminder = self.reminder

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "resource_id": resource_id,
                "scope": scope,
            }
        )
        if duration_minutes is not UNSET:
            field_dict["duration_minutes"] = duration_minutes
        if expected_edits is not UNSET:
            field_dict["expected_edits"] = expected_edits
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if freeze_id is not UNSET:
            field_dict["freeze_id"] = freeze_id
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reminder is not UNSET:
            field_dict["reminder"] = reminder

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        resource_id = d.pop("resource_id")

        scope = ServiceSetInstallReconcileFreezeRequestScope(d.pop("scope"))

        duration_minutes = d.pop("duration_minutes", UNSET)

        expected_edits = d.pop("expected_edits", UNSET)

        expires_at = d.pop("expires_at", UNSET)

        freeze_id = d.pop("freeze_id", UNSET)

        reason = d.pop("reason", UNSET)

        reminder = d.pop("reminder", UNSET)

        service_set_install_reconcile_freeze_request = cls(
            resource_id=resource_id,
            scope=scope,
            duration_minutes=duration_minutes,
            expected_edits=expected_edits,
            expires_at=expires_at,
            freeze_id=freeze_id,
            reason=reason,
            reminder=reminder,
        )

        service_set_install_reconcile_freeze_request.additional_properties = d
        return service_set_install_reconcile_freeze_request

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
