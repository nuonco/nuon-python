from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceReconcileCycleResponse")


@_attrs_define
class ServiceReconcileCycleResponse:
    """
    Attributes:
        cycle_id (str | Unset):
        restarting (bool | Unset):
        workflow_id (str | Unset):
    """

    cycle_id: str | Unset = UNSET
    restarting: bool | Unset = UNSET
    workflow_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cycle_id = self.cycle_id

        restarting = self.restarting

        workflow_id = self.workflow_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cycle_id is not UNSET:
            field_dict["cycle_id"] = cycle_id
        if restarting is not UNSET:
            field_dict["restarting"] = restarting
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        cycle_id = d.pop("cycle_id", UNSET)

        restarting = d.pop("restarting", UNSET)

        workflow_id = d.pop("workflow_id", UNSET)

        service_reconcile_cycle_response = cls(
            cycle_id=cycle_id,
            restarting=restarting,
            workflow_id=workflow_id,
        )

        service_reconcile_cycle_response.additional_properties = d
        return service_reconcile_cycle_response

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
