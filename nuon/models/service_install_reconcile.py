from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_install_reconcile_convergence import ServiceInstallReconcileConvergence
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_install_reconcile_freeze import AppInstallReconcileFreeze
    from ..models.service_install_overview_commit import ServiceInstallOverviewCommit
    from ..models.service_install_reconcile_resource import ServiceInstallReconcileResource
    from ..models.service_install_reconcile_run import ServiceInstallReconcileRun
    from ..models.service_install_reconcile_workflow_ref import ServiceInstallReconcileWorkflowRef
    from ..models.service_install_resource_sync_status_resource import ServiceInstallResourceSyncStatusResource


T = TypeVar("T", bound="ServiceInstallReconcile")


@_attrs_define
class ServiceInstallReconcile:
    """
    Attributes:
        active_cycle_id (str | Unset):
        active_deployments (list[ServiceInstallReconcileWorkflowRef] | Unset):
        app_config_id (str | Unset):
        branch_run (ServiceInstallOverviewCommit | Unset):
        convergence (ServiceInstallReconcileConvergence | Unset):
        draining (bool | Unset):
        drifted_count (int | Unset):
        exempt_runbooks (list[ServiceInstallReconcileWorkflowRef] | Unset):
        freezes (list[AppInstallReconcileFreeze] | Unset):
        in_sync_count (int | Unset):
        inputs_id (str | Unset):
        inputs_updated_at (str | Unset):
        last_successful_cycle_id (str | Unset):
        latest_run (ServiceInstallReconcileRun | Unset):
        mode (str | Unset):
        pending_changes (bool | Unset):
        resources (list[ServiceInstallReconcileResource] | Unset):
        retry_blocked_by_freeze (bool | Unset):
        stack (ServiceInstallResourceSyncStatusResource | Unset):
        unknown_count (int | Unset):
    """

    active_cycle_id: str | Unset = UNSET
    active_deployments: list[ServiceInstallReconcileWorkflowRef] | Unset = UNSET
    app_config_id: str | Unset = UNSET
    branch_run: ServiceInstallOverviewCommit | Unset = UNSET
    convergence: ServiceInstallReconcileConvergence | Unset = UNSET
    draining: bool | Unset = UNSET
    drifted_count: int | Unset = UNSET
    exempt_runbooks: list[ServiceInstallReconcileWorkflowRef] | Unset = UNSET
    freezes: list[AppInstallReconcileFreeze] | Unset = UNSET
    in_sync_count: int | Unset = UNSET
    inputs_id: str | Unset = UNSET
    inputs_updated_at: str | Unset = UNSET
    last_successful_cycle_id: str | Unset = UNSET
    latest_run: ServiceInstallReconcileRun | Unset = UNSET
    mode: str | Unset = UNSET
    pending_changes: bool | Unset = UNSET
    resources: list[ServiceInstallReconcileResource] | Unset = UNSET
    retry_blocked_by_freeze: bool | Unset = UNSET
    stack: ServiceInstallResourceSyncStatusResource | Unset = UNSET
    unknown_count: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active_cycle_id = self.active_cycle_id

        active_deployments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.active_deployments, Unset):
            active_deployments = []
            for active_deployments_item_data in self.active_deployments:
                active_deployments_item = active_deployments_item_data.to_dict()
                active_deployments.append(active_deployments_item)

        app_config_id = self.app_config_id

        branch_run: dict[str, Any] | Unset = UNSET
        if not isinstance(self.branch_run, Unset):
            branch_run = self.branch_run.to_dict()

        convergence: str | Unset = UNSET
        if not isinstance(self.convergence, Unset):
            convergence = self.convergence.value

        draining = self.draining

        drifted_count = self.drifted_count

        exempt_runbooks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exempt_runbooks, Unset):
            exempt_runbooks = []
            for exempt_runbooks_item_data in self.exempt_runbooks:
                exempt_runbooks_item = exempt_runbooks_item_data.to_dict()
                exempt_runbooks.append(exempt_runbooks_item)

        freezes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.freezes, Unset):
            freezes = []
            for freezes_item_data in self.freezes:
                freezes_item = freezes_item_data.to_dict()
                freezes.append(freezes_item)

        in_sync_count = self.in_sync_count

        inputs_id = self.inputs_id

        inputs_updated_at = self.inputs_updated_at

        last_successful_cycle_id = self.last_successful_cycle_id

        latest_run: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest_run, Unset):
            latest_run = self.latest_run.to_dict()

        mode = self.mode

        pending_changes = self.pending_changes

        resources: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = []
            for resources_item_data in self.resources:
                resources_item = resources_item_data.to_dict()
                resources.append(resources_item)

        retry_blocked_by_freeze = self.retry_blocked_by_freeze

        stack: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stack, Unset):
            stack = self.stack.to_dict()

        unknown_count = self.unknown_count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active_cycle_id is not UNSET:
            field_dict["active_cycle_id"] = active_cycle_id
        if active_deployments is not UNSET:
            field_dict["active_deployments"] = active_deployments
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if branch_run is not UNSET:
            field_dict["branch_run"] = branch_run
        if convergence is not UNSET:
            field_dict["convergence"] = convergence
        if draining is not UNSET:
            field_dict["draining"] = draining
        if drifted_count is not UNSET:
            field_dict["drifted_count"] = drifted_count
        if exempt_runbooks is not UNSET:
            field_dict["exempt_runbooks"] = exempt_runbooks
        if freezes is not UNSET:
            field_dict["freezes"] = freezes
        if in_sync_count is not UNSET:
            field_dict["in_sync_count"] = in_sync_count
        if inputs_id is not UNSET:
            field_dict["inputs_id"] = inputs_id
        if inputs_updated_at is not UNSET:
            field_dict["inputs_updated_at"] = inputs_updated_at
        if last_successful_cycle_id is not UNSET:
            field_dict["last_successful_cycle_id"] = last_successful_cycle_id
        if latest_run is not UNSET:
            field_dict["latest_run"] = latest_run
        if mode is not UNSET:
            field_dict["mode"] = mode
        if pending_changes is not UNSET:
            field_dict["pending_changes"] = pending_changes
        if resources is not UNSET:
            field_dict["resources"] = resources
        if retry_blocked_by_freeze is not UNSET:
            field_dict["retry_blocked_by_freeze"] = retry_blocked_by_freeze
        if stack is not UNSET:
            field_dict["stack"] = stack
        if unknown_count is not UNSET:
            field_dict["unknown_count"] = unknown_count

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_install_reconcile_freeze import AppInstallReconcileFreeze  # noqa: PLC0415
        from ..models.service_install_overview_commit import ServiceInstallOverviewCommit  # noqa: PLC0415
        from ..models.service_install_reconcile_resource import ServiceInstallReconcileResource  # noqa: PLC0415
        from ..models.service_install_reconcile_run import ServiceInstallReconcileRun  # noqa: PLC0415
        from ..models.service_install_reconcile_workflow_ref import ServiceInstallReconcileWorkflowRef  # noqa: PLC0415
        from ..models.service_install_resource_sync_status_resource import ServiceInstallResourceSyncStatusResource  # noqa: PLC0415

        d = dict(src_dict)
        active_cycle_id = d.pop("active_cycle_id", UNSET)

        _active_deployments = d.pop("active_deployments", UNSET)
        active_deployments: list[ServiceInstallReconcileWorkflowRef] | Unset = UNSET
        if _active_deployments is not UNSET:
            active_deployments = []
            for active_deployments_item_data in _active_deployments:
                active_deployments_item = ServiceInstallReconcileWorkflowRef.from_dict(active_deployments_item_data)

                active_deployments.append(active_deployments_item)

        app_config_id = d.pop("app_config_id", UNSET)

        _branch_run = d.pop("branch_run", UNSET)
        branch_run: ServiceInstallOverviewCommit | Unset
        if isinstance(_branch_run, Unset):
            branch_run = UNSET
        else:
            branch_run = ServiceInstallOverviewCommit.from_dict(_branch_run)

        _convergence = d.pop("convergence", UNSET)
        convergence: ServiceInstallReconcileConvergence | Unset
        if isinstance(_convergence, Unset):
            convergence = UNSET
        else:
            convergence = ServiceInstallReconcileConvergence(_convergence)

        draining = d.pop("draining", UNSET)

        drifted_count = d.pop("drifted_count", UNSET)

        _exempt_runbooks = d.pop("exempt_runbooks", UNSET)
        exempt_runbooks: list[ServiceInstallReconcileWorkflowRef] | Unset = UNSET
        if _exempt_runbooks is not UNSET:
            exempt_runbooks = []
            for exempt_runbooks_item_data in _exempt_runbooks:
                exempt_runbooks_item = ServiceInstallReconcileWorkflowRef.from_dict(exempt_runbooks_item_data)

                exempt_runbooks.append(exempt_runbooks_item)

        _freezes = d.pop("freezes", UNSET)
        freezes: list[AppInstallReconcileFreeze] | Unset = UNSET
        if _freezes is not UNSET:
            freezes = []
            for freezes_item_data in _freezes:
                freezes_item = AppInstallReconcileFreeze.from_dict(freezes_item_data)

                freezes.append(freezes_item)

        in_sync_count = d.pop("in_sync_count", UNSET)

        inputs_id = d.pop("inputs_id", UNSET)

        inputs_updated_at = d.pop("inputs_updated_at", UNSET)

        last_successful_cycle_id = d.pop("last_successful_cycle_id", UNSET)

        _latest_run = d.pop("latest_run", UNSET)
        latest_run: ServiceInstallReconcileRun | Unset
        if isinstance(_latest_run, Unset):
            latest_run = UNSET
        else:
            latest_run = ServiceInstallReconcileRun.from_dict(_latest_run)

        mode = d.pop("mode", UNSET)

        pending_changes = d.pop("pending_changes", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: list[ServiceInstallReconcileResource] | Unset = UNSET
        if _resources is not UNSET:
            resources = []
            for resources_item_data in _resources:
                resources_item = ServiceInstallReconcileResource.from_dict(resources_item_data)

                resources.append(resources_item)

        retry_blocked_by_freeze = d.pop("retry_blocked_by_freeze", UNSET)

        _stack = d.pop("stack", UNSET)
        stack: ServiceInstallResourceSyncStatusResource | Unset
        if isinstance(_stack, Unset):
            stack = UNSET
        else:
            stack = ServiceInstallResourceSyncStatusResource.from_dict(_stack)

        unknown_count = d.pop("unknown_count", UNSET)

        service_install_reconcile = cls(
            active_cycle_id=active_cycle_id,
            active_deployments=active_deployments,
            app_config_id=app_config_id,
            branch_run=branch_run,
            convergence=convergence,
            draining=draining,
            drifted_count=drifted_count,
            exempt_runbooks=exempt_runbooks,
            freezes=freezes,
            in_sync_count=in_sync_count,
            inputs_id=inputs_id,
            inputs_updated_at=inputs_updated_at,
            last_successful_cycle_id=last_successful_cycle_id,
            latest_run=latest_run,
            mode=mode,
            pending_changes=pending_changes,
            resources=resources,
            retry_blocked_by_freeze=retry_blocked_by_freeze,
            stack=stack,
            unknown_count=unknown_count,
        )

        service_install_reconcile.additional_properties = d
        return service_install_reconcile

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
