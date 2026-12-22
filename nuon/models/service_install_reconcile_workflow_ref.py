from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceInstallReconcileWorkflowRef")


@_attrs_define
class ServiceInstallReconcileWorkflowRef:
    """
    Attributes:
        name (str | Unset):
        sequence (int | Unset):
        status (str | Unset):
        type_ (str | Unset):
        workflow_id (str | Unset):
    """

    name: str | Unset = UNSET
    sequence: int | Unset = UNSET
    status: str | Unset = UNSET
    type_: str | Unset = UNSET
    workflow_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        sequence = self.sequence

        status = self.status

        type_ = self.type_

        workflow_id = self.workflow_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if sequence is not UNSET:
            field_dict["sequence"] = sequence
        if status is not UNSET:
            field_dict["status"] = status
        if type_ is not UNSET:
            field_dict["type"] = type_
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        name = d.pop("name", UNSET)

        sequence = d.pop("sequence", UNSET)

        status = d.pop("status", UNSET)

        type_ = d.pop("type", UNSET)

        workflow_id = d.pop("workflow_id", UNSET)

        service_install_reconcile_workflow_ref = cls(
            name=name,
            sequence=sequence,
            status=status,
            type_=type_,
            workflow_id=workflow_id,
        )

        service_install_reconcile_workflow_ref.additional_properties = d
        return service_install_reconcile_workflow_ref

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
