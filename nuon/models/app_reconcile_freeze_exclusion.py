from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_reconcile_freeze_exclusion_resources import AppReconcileFreezeExclusionResources


T = TypeVar("T", bound="AppReconcileFreezeExclusion")


@_attrs_define
class AppReconcileFreezeExclusion:
    """
    Attributes:
        freeze_id (str | Unset):
        origin (str | Unset):
        reason (str | Unset):
        resources (AppReconcileFreezeExclusionResources | Unset):
    """

    freeze_id: str | Unset = UNSET
    origin: str | Unset = UNSET
    reason: str | Unset = UNSET
    resources: AppReconcileFreezeExclusionResources | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        freeze_id = self.freeze_id

        origin = self.origin

        reason = self.reason

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if freeze_id is not UNSET:
            field_dict["freeze_id"] = freeze_id
        if origin is not UNSET:
            field_dict["origin"] = origin
        if reason is not UNSET:
            field_dict["reason"] = reason
        if resources is not UNSET:
            field_dict["resources"] = resources

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_reconcile_freeze_exclusion_resources import AppReconcileFreezeExclusionResources  # noqa: PLC0415

        d = dict(src_dict)
        freeze_id = d.pop("freeze_id", UNSET)

        origin = d.pop("origin", UNSET)

        reason = d.pop("reason", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: AppReconcileFreezeExclusionResources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = AppReconcileFreezeExclusionResources.from_dict(_resources)

        app_reconcile_freeze_exclusion = cls(
            freeze_id=freeze_id,
            origin=origin,
            reason=reason,
            resources=resources,
        )

        app_reconcile_freeze_exclusion.additional_properties = d
        return app_reconcile_freeze_exclusion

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
