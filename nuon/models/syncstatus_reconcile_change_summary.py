from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.syncstatus_reconcile_change_summary_source_counts import SyncstatusReconcileChangeSummarySourceCounts


T = TypeVar("T", bound="SyncstatusReconcileChangeSummary")


@_attrs_define
class SyncstatusReconcileChangeSummary:
    """
    Attributes:
        causes (list[str] | Unset):
        input_names (list[str] | Unset):
        output_names (list[str] | Unset):
        source_counts (SyncstatusReconcileChangeSummarySourceCounts | Unset):
        sources_truncated (bool | Unset):
    """

    causes: list[str] | Unset = UNSET
    input_names: list[str] | Unset = UNSET
    output_names: list[str] | Unset = UNSET
    source_counts: SyncstatusReconcileChangeSummarySourceCounts | Unset = UNSET
    sources_truncated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        causes: list[str] | Unset = UNSET
        if not isinstance(self.causes, Unset):
            causes = self.causes

        input_names: list[str] | Unset = UNSET
        if not isinstance(self.input_names, Unset):
            input_names = self.input_names

        output_names: list[str] | Unset = UNSET
        if not isinstance(self.output_names, Unset):
            output_names = self.output_names

        source_counts: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_counts, Unset):
            source_counts = self.source_counts.to_dict()

        sources_truncated = self.sources_truncated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if causes is not UNSET:
            field_dict["causes"] = causes
        if input_names is not UNSET:
            field_dict["input_names"] = input_names
        if output_names is not UNSET:
            field_dict["output_names"] = output_names
        if source_counts is not UNSET:
            field_dict["source_counts"] = source_counts
        if sources_truncated is not UNSET:
            field_dict["sources_truncated"] = sources_truncated

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.syncstatus_reconcile_change_summary_source_counts import (
            SyncstatusReconcileChangeSummarySourceCounts,  # noqa: PLC0415
        )

        d = dict(src_dict)
        causes = cast(list[str], d.pop("causes", UNSET))

        input_names = cast(list[str], d.pop("input_names", UNSET))

        output_names = cast(list[str], d.pop("output_names", UNSET))

        _source_counts = d.pop("source_counts", UNSET)
        source_counts: SyncstatusReconcileChangeSummarySourceCounts | Unset
        if isinstance(_source_counts, Unset):
            source_counts = UNSET
        else:
            source_counts = SyncstatusReconcileChangeSummarySourceCounts.from_dict(_source_counts)

        sources_truncated = d.pop("sources_truncated", UNSET)

        syncstatus_reconcile_change_summary = cls(
            causes=causes,
            input_names=input_names,
            output_names=output_names,
            source_counts=source_counts,
            sources_truncated=sources_truncated,
        )

        syncstatus_reconcile_change_summary.additional_properties = d
        return syncstatus_reconcile_change_summary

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
