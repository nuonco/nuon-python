from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_cloud_connection_preset import AppCloudConnectionPreset
from ..models.app_cloud_connection_status import AppCloudConnectionStatus
from ..models.service_app_cloud_connection_platform import ServiceAppCloudConnectionPlatform
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAppCloudConnection")


@_attrs_define
class ServiceAppCloudConnection:
    """
    Attributes:
        id (str | Unset):
        name (str | Unset):
        platform (ServiceAppCloudConnectionPlatform | Unset):
        preset (AppCloudConnectionPreset | Unset):
        status (AppCloudConnectionStatus | Unset):
        target_id (str | Unset):
    """

    id: str | Unset = UNSET
    name: str | Unset = UNSET
    platform: ServiceAppCloudConnectionPlatform | Unset = UNSET
    preset: AppCloudConnectionPreset | Unset = UNSET
    status: AppCloudConnectionStatus | Unset = UNSET
    target_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        name = self.name

        platform: str | Unset = UNSET
        if not isinstance(self.platform, Unset):
            platform = self.platform.value

        preset: str | Unset = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset.value

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        target_id = self.target_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if platform is not UNSET:
            field_dict["platform"] = platform
        if preset is not UNSET:
            field_dict["preset"] = preset
        if status is not UNSET:
            field_dict["status"] = status
        if target_id is not UNSET:
            field_dict["target_id"] = target_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        _platform = d.pop("platform", UNSET)
        platform: ServiceAppCloudConnectionPlatform | Unset
        if isinstance(_platform, Unset):
            platform = UNSET
        else:
            platform = ServiceAppCloudConnectionPlatform(_platform)

        _preset = d.pop("preset", UNSET)
        preset: AppCloudConnectionPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = AppCloudConnectionPreset(_preset)

        _status = d.pop("status", UNSET)
        status: AppCloudConnectionStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AppCloudConnectionStatus(_status)

        target_id = d.pop("target_id", UNSET)

        service_app_cloud_connection = cls(
            id=id,
            name=name,
            platform=platform,
            preset=preset,
            status=status,
            target_id=target_id,
        )

        service_app_cloud_connection.additional_properties = d
        return service_app_cloud_connection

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
