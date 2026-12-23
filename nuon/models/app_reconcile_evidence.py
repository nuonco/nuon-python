from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_reconcile_freeze_exclusion import AppReconcileFreezeExclusion
    from ..models.app_reconcile_resource_drift import AppReconcileResourceDrift
    from ..models.app_reconcile_source import AppReconcileSource


T = TypeVar("T", bound="AppReconcileEvidence")


@_attrs_define
class AppReconcileEvidence:
    """
    Attributes:
        freezes (list[AppReconcileFreezeExclusion] | Unset):
        resources (list[AppReconcileResourceDrift] | Unset):
        sources (list[AppReconcileSource] | Unset):
        sources_truncated (bool | Unset):
    """

    freezes: list[AppReconcileFreezeExclusion] | Unset = UNSET
    resources: list[AppReconcileResourceDrift] | Unset = UNSET
    sources: list[AppReconcileSource] | Unset = UNSET
    sources_truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        freezes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.freezes, Unset):
            freezes = []
            for freezes_item_data in self.freezes:
                freezes_item = freezes_item_data.to_dict()
                freezes.append(freezes_item)

        resources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = []
            for resources_item_data in self.resources:
                resources_item = resources_item_data.to_dict()
                resources.append(resources_item)

        sources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.sources, Unset):
            sources = []
            for sources_item_data in self.sources:
                sources_item = sources_item_data.to_dict()
                sources.append(sources_item)

        sources_truncated = self.sources_truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if freezes is not UNSET:
            field_dict["freezes"] = freezes
        if resources is not UNSET:
            field_dict["resources"] = resources
        if sources is not UNSET:
            field_dict["sources"] = sources
        if sources_truncated is not UNSET:
            field_dict["sources_truncated"] = sources_truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_reconcile_freeze_exclusion import AppReconcileFreezeExclusion  # noqa: PLC0415
        from ..models.app_reconcile_resource_drift import AppReconcileResourceDrift  # noqa: PLC0415
        from ..models.app_reconcile_source import AppReconcileSource  # noqa: PLC0415

        d = dict(src_dict)
        _freezes = d.pop("freezes", UNSET)
        freezes: list[AppReconcileFreezeExclusion] | Unset = UNSET
        if _freezes is not UNSET:
            freezes = []
            for freezes_item_data in _freezes:
                freezes_item = AppReconcileFreezeExclusion.from_dict(freezes_item_data)

                freezes.append(freezes_item)

        _resources = d.pop("resources", UNSET)
        resources: list[AppReconcileResourceDrift] | Unset = UNSET
        if _resources is not UNSET:
            resources = []
            for resources_item_data in _resources:
                resources_item = AppReconcileResourceDrift.from_dict(resources_item_data)

                resources.append(resources_item)

        _sources = d.pop("sources", UNSET)
        sources: list[AppReconcileSource] | Unset = UNSET
        if _sources is not UNSET:
            sources = []
            for sources_item_data in _sources:
                sources_item = AppReconcileSource.from_dict(sources_item_data)

                sources.append(sources_item)

        sources_truncated = d.pop("sources_truncated", UNSET)

        app_reconcile_evidence = cls(
            freezes=freezes,
            resources=resources,
            sources=sources,
            sources_truncated=sources_truncated,
        )

        app_reconcile_evidence.additional_properties = d
        return app_reconcile_evidence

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
