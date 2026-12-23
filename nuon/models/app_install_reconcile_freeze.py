from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_install_reconcile_freeze_scope import AppInstallReconcileFreezeScope
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_reconcile_freeze_revision import AppReconcileFreezeRevision


T = TypeVar("T", bound="AppInstallReconcileFreeze")


@_attrs_define
class AppInstallReconcileFreeze:
    """
    Attributes:
        created_at (str | Unset):
        created_by_id (str | Unset):
        expired (bool | Unset):
        expires_at (str | Unset):
        id (str | Unset):
        reason (str | Unset):
        released_at (str | Unset):
        released_by_id (str | Unset):
        reminder (str | Unset):
        resource_id (str | Unset):
        resource_name (str | Unset):
        revisions (list[AppReconcileFreezeRevision] | Unset):
        scope (AppInstallReconcileFreezeScope | Unset):
    """

    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    expired: bool | Unset = UNSET
    expires_at: str | Unset = UNSET
    id: str | Unset = UNSET
    reason: str | Unset = UNSET
    released_at: str | Unset = UNSET
    released_by_id: str | Unset = UNSET
    reminder: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    resource_name: str | Unset = UNSET
    revisions: list[AppReconcileFreezeRevision] | Unset = UNSET
    scope: AppInstallReconcileFreezeScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        created_by_id = self.created_by_id

        expired = self.expired

        expires_at = self.expires_at

        id = self.id

        reason = self.reason

        released_at = self.released_at

        released_by_id = self.released_by_id

        reminder = self.reminder

        resource_id = self.resource_id

        resource_name = self.resource_name

        revisions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.revisions, Unset):
            revisions = []
            for revisions_item_data in self.revisions:
                revisions_item = revisions_item_data.to_dict()
                revisions.append(revisions_item)

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if expired is not UNSET:
            field_dict["expired"] = expired
        if expires_at is not UNSET:
            field_dict["expires_at"] = expires_at
        if id is not UNSET:
            field_dict["id"] = id
        if reason is not UNSET:
            field_dict["reason"] = reason
        if released_at is not UNSET:
            field_dict["released_at"] = released_at
        if released_by_id is not UNSET:
            field_dict["released_by_id"] = released_by_id
        if reminder is not UNSET:
            field_dict["reminder"] = reminder
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if resource_name is not UNSET:
            field_dict["resource_name"] = resource_name
        if revisions is not UNSET:
            field_dict["revisions"] = revisions
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_reconcile_freeze_revision import AppReconcileFreezeRevision  # noqa: PLC0415

        d = dict(src_dict)
        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        expired = d.pop("expired", UNSET)

        expires_at = d.pop("expires_at", UNSET)

        id = d.pop("id", UNSET)

        reason = d.pop("reason", UNSET)

        released_at = d.pop("released_at", UNSET)

        released_by_id = d.pop("released_by_id", UNSET)

        reminder = d.pop("reminder", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        resource_name = d.pop("resource_name", UNSET)

        _revisions = d.pop("revisions", UNSET)
        revisions: list[AppReconcileFreezeRevision] | Unset = UNSET
        if _revisions is not UNSET:
            revisions = []
            for revisions_item_data in _revisions:
                revisions_item = AppReconcileFreezeRevision.from_dict(revisions_item_data)

                revisions.append(revisions_item)

        _scope = d.pop("scope", UNSET)
        scope: AppInstallReconcileFreezeScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = AppInstallReconcileFreezeScope(_scope)

        app_install_reconcile_freeze = cls(
            created_at=created_at,
            created_by_id=created_by_id,
            expired=expired,
            expires_at=expires_at,
            id=id,
            reason=reason,
            released_at=released_at,
            released_by_id=released_by_id,
            reminder=reminder,
            resource_id=resource_id,
            resource_name=resource_name,
            revisions=revisions,
            scope=scope,
        )

        app_install_reconcile_freeze.additional_properties = d
        return app_install_reconcile_freeze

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
