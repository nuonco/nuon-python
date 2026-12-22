from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceReconcileAttempt")


@_attrs_define
class ServiceReconcileAttempt:
    """
    Attributes:
        automatic (bool | Unset):
        created_at (str | Unset):
        failed (bool | Unset):
        failure (str | Unset):
        failure_count (int | Unset):
        group_idx (int | Unset):
        group_retry_idx (int | Unset):
        name (str | Unset):
        resource_id (str | Unset):
        status (str | Unset):
        step_id (str | Unset):
        workflow_id (str | Unset):
    """

    automatic: bool | Unset = UNSET
    created_at: str | Unset = UNSET
    failed: bool | Unset = UNSET
    failure: str | Unset = UNSET
    failure_count: int | Unset = UNSET
    group_idx: int | Unset = UNSET
    group_retry_idx: int | Unset = UNSET
    name: str | Unset = UNSET
    resource_id: str | Unset = UNSET
    status: str | Unset = UNSET
    step_id: str | Unset = UNSET
    workflow_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        automatic = self.automatic

        created_at = self.created_at

        failed = self.failed

        failure = self.failure

        failure_count = self.failure_count

        group_idx = self.group_idx

        group_retry_idx = self.group_retry_idx

        name = self.name

        resource_id = self.resource_id

        status = self.status

        step_id = self.step_id

        workflow_id = self.workflow_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if automatic is not UNSET:
            field_dict["automatic"] = automatic
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if failed is not UNSET:
            field_dict["failed"] = failed
        if failure is not UNSET:
            field_dict["failure"] = failure
        if failure_count is not UNSET:
            field_dict["failure_count"] = failure_count
        if group_idx is not UNSET:
            field_dict["group_idx"] = group_idx
        if group_retry_idx is not UNSET:
            field_dict["group_retry_idx"] = group_retry_idx
        if name is not UNSET:
            field_dict["name"] = name
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if status is not UNSET:
            field_dict["status"] = status
        if step_id is not UNSET:
            field_dict["step_id"] = step_id
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        automatic = d.pop("automatic", UNSET)

        created_at = d.pop("created_at", UNSET)

        failed = d.pop("failed", UNSET)

        failure = d.pop("failure", UNSET)

        failure_count = d.pop("failure_count", UNSET)

        group_idx = d.pop("group_idx", UNSET)

        group_retry_idx = d.pop("group_retry_idx", UNSET)

        name = d.pop("name", UNSET)

        resource_id = d.pop("resource_id", UNSET)

        status = d.pop("status", UNSET)

        step_id = d.pop("step_id", UNSET)

        workflow_id = d.pop("workflow_id", UNSET)

        service_reconcile_attempt = cls(
            automatic=automatic,
            created_at=created_at,
            failed=failed,
            failure=failure,
            failure_count=failure_count,
            group_idx=group_idx,
            group_retry_idx=group_retry_idx,
            name=name,
            resource_id=resource_id,
            status=status,
            step_id=step_id,
            workflow_id=workflow_id,
        )

        service_reconcile_attempt.additional_properties = d
        return service_reconcile_attempt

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
