from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceRestartInstallReconcileCycleRequest")


@_attrs_define
class ServiceRestartInstallReconcileCycleRequest:
    """
    Attributes:
        expected_app_config_id (str):
        expected_workflow_id (str):
        request_id (str):
        approval_option (str | Unset):
        expected_inputs_id (str | Unset):
        stage (int | Unset):
    """

    expected_app_config_id: str
    expected_workflow_id: str
    request_id: str
    approval_option: str | Unset = UNSET
    expected_inputs_id: str | Unset = UNSET
    stage: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        expected_app_config_id = self.expected_app_config_id

        expected_workflow_id = self.expected_workflow_id

        request_id = self.request_id

        approval_option = self.approval_option

        expected_inputs_id = self.expected_inputs_id

        stage = self.stage

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "expected_app_config_id": expected_app_config_id,
                "expected_workflow_id": expected_workflow_id,
                "request_id": request_id,
            }
        )
        if approval_option is not UNSET:
            field_dict["approval_option"] = approval_option
        if expected_inputs_id is not UNSET:
            field_dict["expected_inputs_id"] = expected_inputs_id
        if stage is not UNSET:
            field_dict["stage"] = stage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        expected_app_config_id = d.pop("expected_app_config_id")

        expected_workflow_id = d.pop("expected_workflow_id")

        request_id = d.pop("request_id")

        approval_option = d.pop("approval_option", UNSET)

        expected_inputs_id = d.pop("expected_inputs_id", UNSET)

        stage = d.pop("stage", UNSET)

        service_restart_install_reconcile_cycle_request = cls(
            expected_app_config_id=expected_app_config_id,
            expected_workflow_id=expected_workflow_id,
            request_id=request_id,
            approval_option=approval_option,
            expected_inputs_id=expected_inputs_id,
            stage=stage,
        )

        service_restart_install_reconcile_cycle_request.additional_properties = d
        return service_restart_install_reconcile_cycle_request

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
