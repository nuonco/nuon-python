from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

if TYPE_CHECKING:
    from ..models.service_install_overview_commit import ServiceInstallOverviewCommit


T = TypeVar("T", bound="ServiceAppFleetResourceDistributionRuns")


@_attrs_define
class ServiceAppFleetResourceDistributionRuns:
    additional_properties: dict[str, ServiceInstallOverviewCommit] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_install_overview_commit import ServiceInstallOverviewCommit  # noqa: PLC0415

        d = dict(src_dict)
        service_app_fleet_resource_distribution_runs = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = ServiceInstallOverviewCommit.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        service_app_fleet_resource_distribution_runs.additional_properties = additional_properties
        return service_app_fleet_resource_distribution_runs

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> ServiceInstallOverviewCommit:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: ServiceInstallOverviewCommit) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
