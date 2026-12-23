from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_app_fleet_resource_run import ServiceAppFleetResourceRun


T = TypeVar("T", bound="ServiceAppFleetResource")


@_attrs_define
class ServiceAppFleetResource:
    """
    Attributes:
        component_id (str | Unset):
        distinct_runs (int | Unset):
        name (str | Unset):
        remaining_count (int | Unset):
        runs (list[ServiceAppFleetResourceRun] | Unset):
        total (int | Unset):
        type_ (str | Unset):
        unknown (int | Unset):
        unlinked (int | Unset):
    """

    component_id: str | Unset = UNSET
    distinct_runs: int | Unset = UNSET
    name: str | Unset = UNSET
    remaining_count: int | Unset = UNSET
    runs: list[ServiceAppFleetResourceRun] | Unset = UNSET
    total: int | Unset = UNSET
    type_: str | Unset = UNSET
    unknown: int | Unset = UNSET
    unlinked: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        component_id = self.component_id

        distinct_runs = self.distinct_runs

        name = self.name

        remaining_count = self.remaining_count

        runs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.runs, Unset):
            runs = []
            for runs_item_data in self.runs:
                runs_item = runs_item_data.to_dict()
                runs.append(runs_item)

        total = self.total

        type_ = self.type_

        unknown = self.unknown

        unlinked = self.unlinked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if component_id is not UNSET:
            field_dict["component_id"] = component_id
        if distinct_runs is not UNSET:
            field_dict["distinct_runs"] = distinct_runs
        if name is not UNSET:
            field_dict["name"] = name
        if remaining_count is not UNSET:
            field_dict["remaining_count"] = remaining_count
        if runs is not UNSET:
            field_dict["runs"] = runs
        if total is not UNSET:
            field_dict["total"] = total
        if type_ is not UNSET:
            field_dict["type"] = type_
        if unknown is not UNSET:
            field_dict["unknown"] = unknown
        if unlinked is not UNSET:
            field_dict["unlinked"] = unlinked

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_app_fleet_resource_run import ServiceAppFleetResourceRun  # noqa: PLC0415

        d = dict(src_dict)
        component_id = d.pop("component_id", UNSET)

        distinct_runs = d.pop("distinct_runs", UNSET)

        name = d.pop("name", UNSET)

        remaining_count = d.pop("remaining_count", UNSET)

        _runs = d.pop("runs", UNSET)
        runs: list[ServiceAppFleetResourceRun] | Unset = UNSET
        if _runs is not UNSET:
            runs = []
            for runs_item_data in _runs:
                runs_item = ServiceAppFleetResourceRun.from_dict(runs_item_data)

                runs.append(runs_item)

        total = d.pop("total", UNSET)

        type_ = d.pop("type", UNSET)

        unknown = d.pop("unknown", UNSET)

        unlinked = d.pop("unlinked", UNSET)

        service_app_fleet_resource = cls(
            component_id=component_id,
            distinct_runs=distinct_runs,
            name=name,
            remaining_count=remaining_count,
            runs=runs,
            total=total,
            type_=type_,
            unknown=unknown,
            unlinked=unlinked,
        )

        service_app_fleet_resource.additional_properties = d
        return service_app_fleet_resource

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
