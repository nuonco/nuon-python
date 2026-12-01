from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppDriftedObject")


@_attrs_define
class AppDriftedObject:
    """
    Attributes:
        drift_check_id (str | Unset):
        drift_check_workflow_id (str | Unset):
        install_id (str | Unset):
        live_artifact_id (str | Unset):
        live_id (str | Unset):
        org_id (str | Unset):
        resource_id (str | Unset):
        resource_name (str | Unset):
        resource_type (str | Unset):
    """

    drift_check_id: str | Unset = UNSET
    drift_check_workflow_id: str | Unset = UNSET
    install_id: str | Unset = UNSET
    live_artifact_id: str | Unset = UNSET
    live_id: str | Unset = UNSET
    org_id: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    resource_name: str | Unset = UNSET
    resource_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        drift_check_id = self.drift_check_id

        drift_check_workflow_id = self.drift_check_workflow_id

        install_id = self.install_id

        live_artifact_id = self.live_artifact_id

        live_id = self.live_id

        org_id = self.org_id

        resource_id = self.resource_id

        resource_name = self.resource_name

        resource_type = self.resource_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if drift_check_id is not UNSET:
            field_dict["drift_check_id"] = drift_check_id
        if drift_check_workflow_id is not UNSET:
            field_dict["drift_check_workflow_id"] = drift_check_workflow_id
        if install_id is not UNSET:
            field_dict["install_id"] = install_id
        if live_artifact_id is not UNSET:
            field_dict["live_artifact_id"] = live_artifact_id
        if live_id is not UNSET:
            field_dict["live_id"] = live_id
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if resource_name is not UNSET:
            field_dict["resource_name"] = resource_name
        if resource_type is not UNSET:
            field_dict["resource_type"] = resource_type

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        drift_check_id = d.pop("drift_check_id", UNSET)

        drift_check_workflow_id = d.pop("drift_check_workflow_id", UNSET)

        install_id = d.pop("install_id", UNSET)

        live_artifact_id = d.pop("live_artifact_id", UNSET)

        live_id = d.pop("live_id", UNSET)

        org_id = d.pop("org_id", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        resource_name = d.pop("resource_name", UNSET)

        resource_type = d.pop("resource_type", UNSET)

        app_drifted_object = cls(
            drift_check_id=drift_check_id,
            drift_check_workflow_id=drift_check_workflow_id,
            install_id=install_id,
            live_artifact_id=live_artifact_id,
            live_id=live_id,
            org_id=org_id,
            resource_id=resource_id,
            resource_name=resource_name,
            resource_type=resource_type,
        )

        app_drifted_object.additional_properties = d
        return app_drifted_object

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
