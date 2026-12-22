from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceInstallPhoneHomeDeprovisionRequest")


@_attrs_define
class ServiceInstallPhoneHomeDeprovisionRequest:
    """
    Attributes:
        request_id (str): RequestID identifies one wait of a stack delete. A new ID joins the running
            deprovision, or the last successful one if nothing was deployed since. It starts
            a new one only when there is none to join or the last one failed or was cancelled.
        hand_off (bool | Unset): HandOff says this wait is timing out and the next one takes over WorkflowID.
        workflow_id (str | Unset): WorkflowID is the deprovision an earlier poll returned, so later polls keep
            reporting on the same one.
    """

    request_id: str
    hand_off: bool | Unset = UNSET
    workflow_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        request_id = self.request_id

        hand_off = self.hand_off

        workflow_id = self.workflow_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "request_id": request_id,
            }
        )
        if hand_off is not UNSET:
            field_dict["hand_off"] = hand_off
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        request_id = d.pop("request_id")

        hand_off = d.pop("hand_off", UNSET)

        workflow_id = d.pop("workflow_id", UNSET)

        service_install_phone_home_deprovision_request = cls(
            request_id=request_id,
            hand_off=hand_off,
            workflow_id=workflow_id,
        )

        service_install_phone_home_deprovision_request.additional_properties = d
        return service_install_phone_home_deprovision_request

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
