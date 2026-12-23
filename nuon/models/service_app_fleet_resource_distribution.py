from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_app_fleet_resource import ServiceAppFleetResource
    from ..models.service_app_fleet_resource_distribution_runs import ServiceAppFleetResourceDistributionRuns


T = TypeVar("T", bound="ServiceAppFleetResourceDistribution")


@_attrs_define
class ServiceAppFleetResourceDistribution:
    """
    Attributes:
        resources (list[ServiceAppFleetResource] | Unset):
        runs (ServiceAppFleetResourceDistributionRuns | Unset):
        total_installs (int | Unset):
    """

    resources: list[ServiceAppFleetResource] | Unset = UNSET
    runs: ServiceAppFleetResourceDistributionRuns | Unset = UNSET
    total_installs: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        resources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = []
            for resources_item_data in self.resources:
                resources_item = resources_item_data.to_dict()
                resources.append(resources_item)

        runs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.runs, Unset):
            runs = self.runs.to_dict()

        total_installs = self.total_installs

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if resources is not UNSET:
            field_dict["resources"] = resources
        if runs is not UNSET:
            field_dict["runs"] = runs
        if total_installs is not UNSET:
            field_dict["total_installs"] = total_installs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_app_fleet_resource import ServiceAppFleetResource  # noqa: PLC0415
        from ..models.service_app_fleet_resource_distribution_runs import ServiceAppFleetResourceDistributionRuns  # noqa: PLC0415

        d = dict(src_dict)
        _resources = d.pop("resources", UNSET)
        resources: list[ServiceAppFleetResource] | Unset = UNSET
        if _resources is not UNSET:
            resources = []
            for resources_item_data in _resources:
                resources_item = ServiceAppFleetResource.from_dict(resources_item_data)

                resources.append(resources_item)

        _runs = d.pop("runs", UNSET)
        runs: ServiceAppFleetResourceDistributionRuns | Unset
        if isinstance(_runs, Unset):
            runs = UNSET
        else:
            runs = ServiceAppFleetResourceDistributionRuns.from_dict(_runs)

        total_installs = d.pop("total_installs", UNSET)

        service_app_fleet_resource_distribution = cls(
            resources=resources,
            runs=runs,
            total_installs=total_installs,
        )

        service_app_fleet_resource_distribution.additional_properties = d
        return service_app_fleet_resource_distribution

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
