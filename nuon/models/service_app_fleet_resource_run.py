from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAppFleetResourceRun")


@_attrs_define
class ServiceAppFleetResourceRun:
    """
    Attributes:
        app_config_id (str | Unset):
        count (int | Unset):
        run_id (str | Unset):
    """

    app_config_id: str | Unset = UNSET
    count: int | Unset = UNSET
    run_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_config_id = self.app_config_id

        count = self.count

        run_id = self.run_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if count is not UNSET:
            field_dict["count"] = count
        if run_id is not UNSET:
            field_dict["run_id"] = run_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_config_id = d.pop("app_config_id", UNSET)

        count = d.pop("count", UNSET)

        run_id = d.pop("run_id", UNSET)

        service_app_fleet_resource_run = cls(
            app_config_id=app_config_id,
            count=count,
            run_id=run_id,
        )

        service_app_fleet_resource_run.additional_properties = d
        return service_app_fleet_resource_run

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
