from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_install_reconcile_phase import ServiceInstallReconcilePhase
from ..models.service_install_resource_sync_status_category import ServiceInstallResourceSyncStatusCategory
from ..models.service_install_resource_sync_status_resource_kind import ServiceInstallResourceSyncStatusResourceKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_install_overview_commit import ServiceInstallOverviewCommit
    from ..models.service_install_reconcile_hook import ServiceInstallReconcileHook
    from ..models.service_install_reconcile_resource_changed_inputs import ServiceInstallReconcileResourceChangedInputs
    from ..models.service_install_reconcile_resource_changed_outputs import (
        ServiceInstallReconcileResourceChangedOutputs,
    )
    from ..models.service_install_resource_sync_status_attempt import ServiceInstallResourceSyncStatusAttempt
    from ..models.service_install_resource_sync_status_explanation import ServiceInstallResourceSyncStatusExplanation
    from ..models.service_install_resource_sync_status_open_deployment import (
        ServiceInstallResourceSyncStatusOpenDeployment,
    )
    from ..models.service_install_resource_sync_status_origin import ServiceInstallResourceSyncStatusOrigin
    from ..models.service_install_resource_sync_status_plan import ServiceInstallResourceSyncStatusPlan
    from ..models.service_install_resource_sync_status_stack import ServiceInstallResourceSyncStatusStack


T = TypeVar("T", bound="ServiceInstallReconcileResource")


@_attrs_define
class ServiceInstallReconcileResource:
    """
    Attributes:
        applied_build_id (str | Unset):
        applied_by (ServiceInstallResourceSyncStatusOrigin | Unset):
        applied_config_id (str | Unset):
        applied_deploy_at (str | Unset):
        applied_deploy_id (str | Unset):
        category (ServiceInstallResourceSyncStatusCategory | Unset):
        changed_inputs (ServiceInstallReconcileResourceChangedInputs | Unset):
        changed_outputs (ServiceInstallReconcileResourceChangedOutputs | Unset):
        component_id (str | Unset):
        component_type (str | Unset):
        dependent_ids (list[str] | Unset):
        drift_causes (list[str] | Unset):
        expected_build_id (str | Unset):
        expected_config_id (str | Unset):
        explanation (ServiceInstallResourceSyncStatusExplanation | Unset):
        failure_count (int | Unset):
        frozen_by (list[str] | Unset):
        frozen_upstreams (list[str] | Unset):
        hooks (list[ServiceInstallReconcileHook] | Unset):
        id (str | Unset):
        inputs_state (str | Unset):
        keeps_drifting (bool | Unset):
        keeps_drifting_reason (str | Unset):
        kind (ServiceInstallResourceSyncStatusResourceKind | Unset):
        last_attempt (ServiceInstallResourceSyncStatusAttempt | Unset):
        name (str | Unset):
        needs_reconcile (bool | Unset):
        newer_branch_runs (int | None | Unset):
        open_deployment (ServiceInstallResourceSyncStatusOpenDeployment | Unset):
        outputs_state (str | Unset):
        pending_branch_runs (list[ServiceInstallOverviewCommit] | Unset):
        phase (ServiceInstallReconcilePhase | Unset):
        phase_step_id (str | Unset):
        plan (ServiceInstallResourceSyncStatusPlan | Unset):
        reason (str | Unset):
        stack (ServiceInstallResourceSyncStatusStack | Unset):
        stage (int | Unset):
        state_checked_at (str | Unset):
        status (str | Unset):
        step_name (str | Unset):
    """

    applied_build_id: str | Unset = UNSET
    applied_by: ServiceInstallResourceSyncStatusOrigin | Unset = UNSET
    applied_config_id: str | Unset = UNSET
    applied_deploy_at: str | Unset = UNSET
    applied_deploy_id: str | Unset = UNSET
    category: ServiceInstallResourceSyncStatusCategory | Unset = UNSET
    changed_inputs: ServiceInstallReconcileResourceChangedInputs | Unset = UNSET
    changed_outputs: ServiceInstallReconcileResourceChangedOutputs | Unset = UNSET
    component_id: str | Unset = UNSET
    component_type: str | Unset = UNSET
    dependent_ids: list[str] | Unset = UNSET
    drift_causes: list[str] | Unset = UNSET
    expected_build_id: str | Unset = UNSET
    expected_config_id: str | Unset = UNSET
    explanation: ServiceInstallResourceSyncStatusExplanation | Unset = UNSET
    failure_count: int | Unset = UNSET
    frozen_by: list[str] | Unset = UNSET
    frozen_upstreams: list[str] | Unset = UNSET
    hooks: list[ServiceInstallReconcileHook] | Unset = UNSET
    id: str | Unset = UNSET
    inputs_state: str | Unset = UNSET
    keeps_drifting: bool | Unset = UNSET
    keeps_drifting_reason: str | Unset = UNSET
    kind: ServiceInstallResourceSyncStatusResourceKind | Unset = UNSET
    last_attempt: ServiceInstallResourceSyncStatusAttempt | Unset = UNSET
    name: str | Unset = UNSET
    needs_reconcile: bool | Unset = UNSET
    newer_branch_runs: int | None | Unset = UNSET
    open_deployment: ServiceInstallResourceSyncStatusOpenDeployment | Unset = UNSET
    outputs_state: str | Unset = UNSET
    pending_branch_runs: list[ServiceInstallOverviewCommit] | Unset = UNSET
    phase: ServiceInstallReconcilePhase | Unset = UNSET
    phase_step_id: str | Unset = UNSET
    plan: ServiceInstallResourceSyncStatusPlan | Unset = UNSET
    reason: str | Unset = UNSET
    stack: ServiceInstallResourceSyncStatusStack | Unset = UNSET
    stage: int | Unset = UNSET
    state_checked_at: str | Unset = UNSET
    status: str | Unset = UNSET
    step_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        applied_build_id = self.applied_build_id

        applied_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.applied_by, Unset):
            applied_by = self.applied_by.to_dict()

        applied_config_id = self.applied_config_id

        applied_deploy_at = self.applied_deploy_at

        applied_deploy_id = self.applied_deploy_id

        category: str | Unset = UNSET
        if not isinstance(self.category, Unset):
            category = self.category.value

        changed_inputs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.changed_inputs, Unset):
            changed_inputs = self.changed_inputs.to_dict()

        changed_outputs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.changed_outputs, Unset):
            changed_outputs = self.changed_outputs.to_dict()

        component_id = self.component_id

        component_type = self.component_type

        dependent_ids: list[str] | Unset = UNSET
        if not isinstance(self.dependent_ids, Unset):
            dependent_ids = self.dependent_ids

        drift_causes: list[str] | Unset = UNSET
        if not isinstance(self.drift_causes, Unset):
            drift_causes = self.drift_causes

        expected_build_id = self.expected_build_id

        expected_config_id = self.expected_config_id

        explanation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.explanation, Unset):
            explanation = self.explanation.to_dict()

        failure_count = self.failure_count

        frozen_by: list[str] | Unset = UNSET
        if not isinstance(self.frozen_by, Unset):
            frozen_by = self.frozen_by

        frozen_upstreams: list[str] | Unset = UNSET
        if not isinstance(self.frozen_upstreams, Unset):
            frozen_upstreams = self.frozen_upstreams

        hooks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.hooks, Unset):
            hooks = []
            for hooks_item_data in self.hooks:
                hooks_item = hooks_item_data.to_dict()
                hooks.append(hooks_item)

        id = self.id

        inputs_state = self.inputs_state

        keeps_drifting = self.keeps_drifting

        keeps_drifting_reason = self.keeps_drifting_reason

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind.value

        last_attempt: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_attempt, Unset):
            last_attempt = self.last_attempt.to_dict()

        name = self.name

        needs_reconcile = self.needs_reconcile

        newer_branch_runs: int | None | Unset
        if isinstance(self.newer_branch_runs, Unset):
            newer_branch_runs = UNSET
        else:
            newer_branch_runs = self.newer_branch_runs

        open_deployment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.open_deployment, Unset):
            open_deployment = self.open_deployment.to_dict()

        outputs_state = self.outputs_state

        pending_branch_runs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.pending_branch_runs, Unset):
            pending_branch_runs = []
            for pending_branch_runs_item_data in self.pending_branch_runs:
                pending_branch_runs_item = pending_branch_runs_item_data.to_dict()
                pending_branch_runs.append(pending_branch_runs_item)

        phase: str | Unset = UNSET
        if not isinstance(self.phase, Unset):
            phase = self.phase.value

        phase_step_id = self.phase_step_id

        plan: dict[str, Any] | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan.to_dict()

        reason = self.reason

        stack: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stack, Unset):
            stack = self.stack.to_dict()

        stage = self.stage

        state_checked_at = self.state_checked_at

        status = self.status

        step_name = self.step_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if applied_build_id is not UNSET:
            field_dict["applied_build_id"] = applied_build_id
        if applied_by is not UNSET:
            field_dict["applied_by"] = applied_by
        if applied_config_id is not UNSET:
            field_dict["applied_config_id"] = applied_config_id
        if applied_deploy_at is not UNSET:
            field_dict["applied_deploy_at"] = applied_deploy_at
        if applied_deploy_id is not UNSET:
            field_dict["applied_deploy_id"] = applied_deploy_id
        if category is not UNSET:
            field_dict["category"] = category
        if changed_inputs is not UNSET:
            field_dict["changed_inputs"] = changed_inputs
        if changed_outputs is not UNSET:
            field_dict["changed_outputs"] = changed_outputs
        if component_id is not UNSET:
            field_dict["component_id"] = component_id
        if component_type is not UNSET:
            field_dict["component_type"] = component_type
        if dependent_ids is not UNSET:
            field_dict["dependent_ids"] = dependent_ids
        if drift_causes is not UNSET:
            field_dict["drift_causes"] = drift_causes
        if expected_build_id is not UNSET:
            field_dict["expected_build_id"] = expected_build_id
        if expected_config_id is not UNSET:
            field_dict["expected_config_id"] = expected_config_id
        if explanation is not UNSET:
            field_dict["explanation"] = explanation
        if failure_count is not UNSET:
            field_dict["failure_count"] = failure_count
        if frozen_by is not UNSET:
            field_dict["frozen_by"] = frozen_by
        if frozen_upstreams is not UNSET:
            field_dict["frozen_upstreams"] = frozen_upstreams
        if hooks is not UNSET:
            field_dict["hooks"] = hooks
        if id is not UNSET:
            field_dict["id"] = id
        if inputs_state is not UNSET:
            field_dict["inputs_state"] = inputs_state
        if keeps_drifting is not UNSET:
            field_dict["keeps_drifting"] = keeps_drifting
        if keeps_drifting_reason is not UNSET:
            field_dict["keeps_drifting_reason"] = keeps_drifting_reason
        if kind is not UNSET:
            field_dict["kind"] = kind
        if last_attempt is not UNSET:
            field_dict["last_attempt"] = last_attempt
        if name is not UNSET:
            field_dict["name"] = name
        if needs_reconcile is not UNSET:
            field_dict["needs_reconcile"] = needs_reconcile
        if newer_branch_runs is not UNSET:
            field_dict["newer_branch_runs"] = newer_branch_runs
        if open_deployment is not UNSET:
            field_dict["open_deployment"] = open_deployment
        if outputs_state is not UNSET:
            field_dict["outputs_state"] = outputs_state
        if pending_branch_runs is not UNSET:
            field_dict["pending_branch_runs"] = pending_branch_runs
        if phase is not UNSET:
            field_dict["phase"] = phase
        if phase_step_id is not UNSET:
            field_dict["phase_step_id"] = phase_step_id
        if plan is not UNSET:
            field_dict["plan"] = plan
        if reason is not UNSET:
            field_dict["reason"] = reason
        if stack is not UNSET:
            field_dict["stack"] = stack
        if stage is not UNSET:
            field_dict["stage"] = stage
        if state_checked_at is not UNSET:
            field_dict["state_checked_at"] = state_checked_at
        if status is not UNSET:
            field_dict["status"] = status
        if step_name is not UNSET:
            field_dict["step_name"] = step_name

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_install_overview_commit import ServiceInstallOverviewCommit  # noqa: PLC0415
        from ..models.service_install_reconcile_hook import ServiceInstallReconcileHook  # noqa: PLC0415
        from ..models.service_install_reconcile_resource_changed_inputs import (
            ServiceInstallReconcileResourceChangedInputs,  # noqa: PLC0415
        )
        from ..models.service_install_reconcile_resource_changed_outputs import (
            ServiceInstallReconcileResourceChangedOutputs,  # noqa: PLC0415
        )
        from ..models.service_install_resource_sync_status_attempt import ServiceInstallResourceSyncStatusAttempt  # noqa: PLC0415
        from ..models.service_install_resource_sync_status_explanation import (
            ServiceInstallResourceSyncStatusExplanation,  # noqa: PLC0415
        )
        from ..models.service_install_resource_sync_status_open_deployment import (
            ServiceInstallResourceSyncStatusOpenDeployment,  # noqa: PLC0415
        )
        from ..models.service_install_resource_sync_status_origin import ServiceInstallResourceSyncStatusOrigin  # noqa: PLC0415
        from ..models.service_install_resource_sync_status_plan import ServiceInstallResourceSyncStatusPlan  # noqa: PLC0415
        from ..models.service_install_resource_sync_status_stack import ServiceInstallResourceSyncStatusStack  # noqa: PLC0415

        d = dict(src_dict)
        applied_build_id = d.pop("applied_build_id", UNSET)

        _applied_by = d.pop("applied_by", UNSET)
        applied_by: ServiceInstallResourceSyncStatusOrigin | Unset
        if isinstance(_applied_by, Unset):
            applied_by = UNSET
        else:
            applied_by = ServiceInstallResourceSyncStatusOrigin.from_dict(_applied_by)

        applied_config_id = d.pop("applied_config_id", UNSET)

        applied_deploy_at = d.pop("applied_deploy_at", UNSET)

        applied_deploy_id = d.pop("applied_deploy_id", UNSET)

        _category = d.pop("category", UNSET)
        category: ServiceInstallResourceSyncStatusCategory | Unset
        if isinstance(_category, Unset):
            category = UNSET
        else:
            category = ServiceInstallResourceSyncStatusCategory(_category)

        _changed_inputs = d.pop("changed_inputs", UNSET)
        changed_inputs: ServiceInstallReconcileResourceChangedInputs | Unset
        if isinstance(_changed_inputs, Unset):
            changed_inputs = UNSET
        else:
            changed_inputs = ServiceInstallReconcileResourceChangedInputs.from_dict(_changed_inputs)

        _changed_outputs = d.pop("changed_outputs", UNSET)
        changed_outputs: ServiceInstallReconcileResourceChangedOutputs | Unset
        if isinstance(_changed_outputs, Unset):
            changed_outputs = UNSET
        else:
            changed_outputs = ServiceInstallReconcileResourceChangedOutputs.from_dict(_changed_outputs)

        component_id = d.pop("component_id", UNSET)

        component_type = d.pop("component_type", UNSET)

        dependent_ids = cast(list[str], d.pop("dependent_ids", UNSET))

        drift_causes = cast(list[str], d.pop("drift_causes", UNSET))

        expected_build_id = d.pop("expected_build_id", UNSET)

        expected_config_id = d.pop("expected_config_id", UNSET)

        _explanation = d.pop("explanation", UNSET)
        explanation: ServiceInstallResourceSyncStatusExplanation | Unset
        if isinstance(_explanation, Unset):
            explanation = UNSET
        else:
            explanation = ServiceInstallResourceSyncStatusExplanation.from_dict(_explanation)

        failure_count = d.pop("failure_count", UNSET)

        frozen_by = cast(list[str], d.pop("frozen_by", UNSET))

        frozen_upstreams = cast(list[str], d.pop("frozen_upstreams", UNSET))

        _hooks = d.pop("hooks", UNSET)
        hooks: list[ServiceInstallReconcileHook] | Unset = UNSET
        if _hooks is not UNSET:
            hooks = []
            for hooks_item_data in _hooks:
                hooks_item = ServiceInstallReconcileHook.from_dict(hooks_item_data)

                hooks.append(hooks_item)

        id = d.pop("id", UNSET)

        inputs_state = d.pop("inputs_state", UNSET)

        keeps_drifting = d.pop("keeps_drifting", UNSET)

        keeps_drifting_reason = d.pop("keeps_drifting_reason", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: ServiceInstallResourceSyncStatusResourceKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = ServiceInstallResourceSyncStatusResourceKind(_kind)

        _last_attempt = d.pop("last_attempt", UNSET)
        last_attempt: ServiceInstallResourceSyncStatusAttempt | Unset
        if isinstance(_last_attempt, Unset):
            last_attempt = UNSET
        else:
            last_attempt = ServiceInstallResourceSyncStatusAttempt.from_dict(_last_attempt)

        name = d.pop("name", UNSET)

        needs_reconcile = d.pop("needs_reconcile", UNSET)

        def _parse_newer_branch_runs(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        newer_branch_runs = _parse_newer_branch_runs(d.pop("newer_branch_runs", UNSET))

        _open_deployment = d.pop("open_deployment", UNSET)
        open_deployment: ServiceInstallResourceSyncStatusOpenDeployment | Unset
        if isinstance(_open_deployment, Unset):
            open_deployment = UNSET
        else:
            open_deployment = ServiceInstallResourceSyncStatusOpenDeployment.from_dict(_open_deployment)

        outputs_state = d.pop("outputs_state", UNSET)

        _pending_branch_runs = d.pop("pending_branch_runs", UNSET)
        pending_branch_runs: list[ServiceInstallOverviewCommit] | Unset = UNSET
        if _pending_branch_runs is not UNSET:
            pending_branch_runs = []
            for pending_branch_runs_item_data in _pending_branch_runs:
                pending_branch_runs_item = ServiceInstallOverviewCommit.from_dict(pending_branch_runs_item_data)

                pending_branch_runs.append(pending_branch_runs_item)

        _phase = d.pop("phase", UNSET)
        phase: ServiceInstallReconcilePhase | Unset
        if isinstance(_phase, Unset):
            phase = UNSET
        else:
            phase = ServiceInstallReconcilePhase(_phase)

        phase_step_id = d.pop("phase_step_id", UNSET)

        _plan = d.pop("plan", UNSET)
        plan: ServiceInstallResourceSyncStatusPlan | Unset
        if isinstance(_plan, Unset):
            plan = UNSET
        else:
            plan = ServiceInstallResourceSyncStatusPlan.from_dict(_plan)

        reason = d.pop("reason", UNSET)

        _stack = d.pop("stack", UNSET)
        stack: ServiceInstallResourceSyncStatusStack | Unset
        if isinstance(_stack, Unset):
            stack = UNSET
        else:
            stack = ServiceInstallResourceSyncStatusStack.from_dict(_stack)

        stage = d.pop("stage", UNSET)

        state_checked_at = d.pop("state_checked_at", UNSET)

        status = d.pop("status", UNSET)

        step_name = d.pop("step_name", UNSET)

        service_install_reconcile_resource = cls(
            applied_build_id=applied_build_id,
            applied_by=applied_by,
            applied_config_id=applied_config_id,
            applied_deploy_at=applied_deploy_at,
            applied_deploy_id=applied_deploy_id,
            category=category,
            changed_inputs=changed_inputs,
            changed_outputs=changed_outputs,
            component_id=component_id,
            component_type=component_type,
            dependent_ids=dependent_ids,
            drift_causes=drift_causes,
            expected_build_id=expected_build_id,
            expected_config_id=expected_config_id,
            explanation=explanation,
            failure_count=failure_count,
            frozen_by=frozen_by,
            frozen_upstreams=frozen_upstreams,
            hooks=hooks,
            id=id,
            inputs_state=inputs_state,
            keeps_drifting=keeps_drifting,
            keeps_drifting_reason=keeps_drifting_reason,
            kind=kind,
            last_attempt=last_attempt,
            name=name,
            needs_reconcile=needs_reconcile,
            newer_branch_runs=newer_branch_runs,
            open_deployment=open_deployment,
            outputs_state=outputs_state,
            pending_branch_runs=pending_branch_runs,
            phase=phase,
            phase_step_id=phase_step_id,
            plan=plan,
            reason=reason,
            stack=stack,
            stage=stage,
            state_checked_at=state_checked_at,
            status=status,
            step_name=step_name,
        )

        service_install_reconcile_resource.additional_properties = d
        return service_install_reconcile_resource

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
