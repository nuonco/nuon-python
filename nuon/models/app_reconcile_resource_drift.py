from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_reconcile_resource_drift_output_deploy_ids import AppReconcileResourceDriftOutputDeployIds


T = TypeVar("T", bound="AppReconcileResourceDrift")


@_attrs_define
class AppReconcileResourceDrift:
    """
    Attributes:
        applied_deploy_id (str | Unset):
        causes (list[str] | Unset):
        drift_check_id (str | Unset):
        expected_build_id (str | Unset):
        input_names (list[str] | Unset):
        output_deploy_ids (AppReconcileResourceDriftOutputDeployIds | Unset):
        output_names (list[str] | Unset):
        resource_id (str | Unset):
        resource_name (str | Unset):
        stage (int | Unset):
    """

    applied_deploy_id: str | Unset = UNSET
    causes: list[str] | Unset = UNSET
    drift_check_id: str | Unset = UNSET
    expected_build_id: str | Unset = UNSET
    input_names: list[str] | Unset = UNSET
    output_deploy_ids: AppReconcileResourceDriftOutputDeployIds | Unset = UNSET
    output_names: list[str] | Unset = UNSET
    resource_id: str | Unset = UNSET
    resource_name: str | Unset = UNSET
    stage: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        applied_deploy_id = self.applied_deploy_id

        causes: list[str] | Unset = UNSET
        if not isinstance(self.causes, Unset):
            causes = self.causes

        drift_check_id = self.drift_check_id

        expected_build_id = self.expected_build_id

        input_names: list[str] | Unset = UNSET
        if not isinstance(self.input_names, Unset):
            input_names = self.input_names

        output_deploy_ids: dict[str, Any] | Unset = UNSET
        if not isinstance(self.output_deploy_ids, Unset):
            output_deploy_ids = self.output_deploy_ids.to_dict()

        output_names: list[str] | Unset = UNSET
        if not isinstance(self.output_names, Unset):
            output_names = self.output_names

        resource_id = self.resource_id

        resource_name = self.resource_name

        stage = self.stage

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if applied_deploy_id is not UNSET:
            field_dict["applied_deploy_id"] = applied_deploy_id
        if causes is not UNSET:
            field_dict["causes"] = causes
        if drift_check_id is not UNSET:
            field_dict["drift_check_id"] = drift_check_id
        if expected_build_id is not UNSET:
            field_dict["expected_build_id"] = expected_build_id
        if input_names is not UNSET:
            field_dict["input_names"] = input_names
        if output_deploy_ids is not UNSET:
            field_dict["output_deploy_ids"] = output_deploy_ids
        if output_names is not UNSET:
            field_dict["output_names"] = output_names
        if resource_id is not UNSET:
            field_dict["resource_id"] = resource_id
        if resource_name is not UNSET:
            field_dict["resource_name"] = resource_name
        if stage is not UNSET:
            field_dict["stage"] = stage

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_reconcile_resource_drift_output_deploy_ids import AppReconcileResourceDriftOutputDeployIds  # noqa: PLC0415

        d = dict(src_dict)
        applied_deploy_id = d.pop("applied_deploy_id", UNSET)

        causes = cast(list[str], d.pop("causes", UNSET))

        drift_check_id = d.pop("drift_check_id", UNSET)

        expected_build_id = d.pop("expected_build_id", UNSET)

        input_names = cast(list[str], d.pop("input_names", UNSET))

        _output_deploy_ids = d.pop("output_deploy_ids", UNSET)
        output_deploy_ids: AppReconcileResourceDriftOutputDeployIds | Unset
        if isinstance(_output_deploy_ids, Unset):
            output_deploy_ids = UNSET
        else:
            output_deploy_ids = AppReconcileResourceDriftOutputDeployIds.from_dict(_output_deploy_ids)

        output_names = cast(list[str], d.pop("output_names", UNSET))

        resource_id = d.pop("resource_id", UNSET)

        resource_name = d.pop("resource_name", UNSET)

        stage = d.pop("stage", UNSET)

        app_reconcile_resource_drift = cls(
            applied_deploy_id=applied_deploy_id,
            causes=causes,
            drift_check_id=drift_check_id,
            expected_build_id=expected_build_id,
            input_names=input_names,
            output_deploy_ids=output_deploy_ids,
            output_names=output_names,
            resource_id=resource_id,
            resource_name=resource_name,
            stage=stage,
        )

        app_reconcile_resource_drift.additional_properties = d
        return app_reconcile_resource_drift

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
