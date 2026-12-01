from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_install_resource_sync_status_stack_version_source import (
    ServiceInstallResourceSyncStatusStackVersionSource,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceInstallResourceSyncStatusStack")


@_attrs_define
class ServiceInstallResourceSyncStatusStack:
    """
    Attributes:
        applied_version_id (str | Unset):
        applied_version_source (ServiceInstallResourceSyncStatusStackVersionSource | Unset):
        desired_version_id (str | Unset):
        desired_version_status (str | Unset):
    """

    applied_version_id: str | Unset = UNSET
    applied_version_source: ServiceInstallResourceSyncStatusStackVersionSource | Unset = UNSET
    desired_version_id: str | Unset = UNSET
    desired_version_status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        applied_version_id = self.applied_version_id

        applied_version_source: str | Unset = UNSET
        if not isinstance(self.applied_version_source, Unset):
            applied_version_source = self.applied_version_source.value

        desired_version_id = self.desired_version_id

        desired_version_status = self.desired_version_status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if applied_version_id is not UNSET:
            field_dict["applied_version_id"] = applied_version_id
        if applied_version_source is not UNSET:
            field_dict["applied_version_source"] = applied_version_source
        if desired_version_id is not UNSET:
            field_dict["desired_version_id"] = desired_version_id
        if desired_version_status is not UNSET:
            field_dict["desired_version_status"] = desired_version_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        applied_version_id = d.pop("applied_version_id", UNSET)

        _applied_version_source = d.pop("applied_version_source", UNSET)
        applied_version_source: ServiceInstallResourceSyncStatusStackVersionSource | Unset
        if isinstance(_applied_version_source, Unset):
            applied_version_source = UNSET
        else:
            applied_version_source = ServiceInstallResourceSyncStatusStackVersionSource(_applied_version_source)

        desired_version_id = d.pop("desired_version_id", UNSET)

        desired_version_status = d.pop("desired_version_status", UNSET)

        service_install_resource_sync_status_stack = cls(
            applied_version_id=applied_version_id,
            applied_version_source=applied_version_source,
            desired_version_id=desired_version_id,
            desired_version_status=desired_version_status,
        )

        service_install_resource_sync_status_stack.additional_properties = d
        return service_install_resource_sync_status_stack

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
