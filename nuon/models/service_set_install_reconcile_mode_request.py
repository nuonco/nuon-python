from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceSetInstallReconcileModeRequest")


@_attrs_define
class ServiceSetInstallReconcileModeRequest:
    """
    Attributes:
        mode (str):
        cancel_active_deployments (bool | Unset):
        force_cancel (bool | Unset):
    """

    mode: str
    cancel_active_deployments: bool | Unset = UNSET
    force_cancel: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        mode = self.mode

        cancel_active_deployments = self.cancel_active_deployments

        force_cancel = self.force_cancel

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "mode": mode,
            }
        )
        if cancel_active_deployments is not UNSET:
            field_dict["cancel_active_deployments"] = cancel_active_deployments
        if force_cancel is not UNSET:
            field_dict["force_cancel"] = force_cancel

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        mode = d.pop("mode")

        cancel_active_deployments = d.pop("cancel_active_deployments", UNSET)

        force_cancel = d.pop("force_cancel", UNSET)

        service_set_install_reconcile_mode_request = cls(
            mode=mode,
            cancel_active_deployments=cancel_active_deployments,
            force_cancel=force_cancel,
        )

        service_set_install_reconcile_mode_request.additional_properties = d
        return service_set_install_reconcile_mode_request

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
