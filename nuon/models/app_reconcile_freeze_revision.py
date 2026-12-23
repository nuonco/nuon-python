from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppReconcileFreezeRevision")


@_attrs_define
class AppReconcileFreezeRevision:
    """
    Attributes:
        actor_id (str | Unset):
        at (str | Unset):
        expires_at (str | Unset):
        reason (str | Unset):
        reminder (str | Unset):
        scope (str | Unset):
    """

    actor_id: str | Unset = UNSET
    at: str | Unset = UNSET
    expires_at: str | Unset = UNSET
    reason: str | Unset = UNSET
    reminder: str | Unset = UNSET
    scope: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        actor_id = self.actor_id

        at = self.at

        expires_at = self.expires_at

        reason = self.reason

        reminder = self.reminder

        scope = self.scope

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if actor_id is not UNSET:
            field_dict["actor_id"] = actor_id
        if at is not UNSET:
            field_dict["at"] = at
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if reminder is not UNSET:
            field_dict["reminder"] = reminder
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        actor_id = d.pop("actor_id", UNSET)

        at = d.pop("at", UNSET)

        expires_at = d.pop("expires_at", UNSET)

        reason = d.pop("reason", UNSET)

        reminder = d.pop("reminder", UNSET)

        scope = d.pop("scope", UNSET)

        app_reconcile_freeze_revision = cls(
            actor_id=actor_id,
            at=at,
            expires_at=expires_at,
            reason=reason,
            reminder=reminder,
            scope=scope,
        )

        app_reconcile_freeze_revision.additional_properties = d
        return app_reconcile_freeze_revision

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
