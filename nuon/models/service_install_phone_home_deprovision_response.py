from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_status import AppStatus
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceInstallPhoneHomeDeprovisionResponse")


@_attrs_define
class ServiceInstallPhoneHomeDeprovisionResponse:
    """
    Attributes:
        finished (bool | Unset):
        status (AppStatus | Unset):
        workflow_id (str | Unset):
    """

    finished: bool | Unset = UNSET
    status: AppStatus | Unset = UNSET
    workflow_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        finished = self.finished

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status.value

        workflow_id = self.workflow_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if finished is not UNSET:
            field_dict["finished"] = finished
        if status is not UNSET:
            field_dict["status"] = status
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        finished = d.pop("finished", UNSET)

        _status = d.pop("status", UNSET)
        status: AppStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = AppStatus(_status)

        workflow_id = d.pop("workflow_id", UNSET)

        service_install_phone_home_deprovision_response = cls(
            finished=finished,
            status=status,
            workflow_id=workflow_id,
        )

        service_install_phone_home_deprovision_response.additional_properties = d
        return service_install_phone_home_deprovision_response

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
