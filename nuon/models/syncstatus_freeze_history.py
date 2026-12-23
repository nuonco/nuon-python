from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_install_reconcile_freeze import AppInstallReconcileFreeze


T = TypeVar("T", bound="SyncstatusFreezeHistory")


@_attrs_define
class SyncstatusFreezeHistory:
    """
    Attributes:
        freezes (list[AppInstallReconcileFreeze] | Unset):
        next_ (str | Unset):
    """

    freezes: list[AppInstallReconcileFreeze] | Unset = UNSET
    next_: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        freezes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.freezes, Unset):
            freezes = []
            for freezes_item_data in self.freezes:
                freezes_item = freezes_item_data.to_dict()
                freezes.append(freezes_item)

        next_ = self.next_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if freezes is not UNSET:
            field_dict["freezes"] = freezes
        if next_ is not UNSET:
            field_dict["next"] = next_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_install_reconcile_freeze import AppInstallReconcileFreeze  # noqa: PLC0415

        d = dict(src_dict)
        _freezes = d.pop("freezes", UNSET)
        freezes: list[AppInstallReconcileFreeze] | Unset = UNSET
        if _freezes is not UNSET:
            freezes = []
            for freezes_item_data in _freezes:
                freezes_item = AppInstallReconcileFreeze.from_dict(freezes_item_data)

                freezes.append(freezes_item)

        next_ = d.pop("next", UNSET)

        syncstatus_freeze_history = cls(
            freezes=freezes,
            next_=next_,
        )

        syncstatus_freeze_history.additional_properties = d
        return syncstatus_freeze_history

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
