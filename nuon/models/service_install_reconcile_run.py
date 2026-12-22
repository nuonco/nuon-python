from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_reconcile_evidence import AppReconcileEvidence
    from ..models.app_reconcile_source import AppReconcileSource
    from ..models.service_install_overview_commit import ServiceInstallOverviewCommit
    from ..models.service_install_reconcile_run_input_changes import ServiceInstallReconcileRunInputChanges
    from ..models.service_install_reconcile_run_output_changes import ServiceInstallReconcileRunOutputChanges
    from ..models.service_install_reconcile_workflow_ref import ServiceInstallReconcileWorkflowRef
    from ..models.service_reconcile_attempt import ServiceReconcileAttempt
    from ..models.syncstatus_reconcile_change_summary import SyncstatusReconcileChangeSummary


T = TypeVar("T", bound="ServiceInstallReconcileRun")


@_attrs_define
class ServiceInstallReconcileRun:
    """
    Attributes:
        active (bool | Unset):
        actor_id (str | Unset):
        app_config_id (str | Unset):
        attempts (list[ServiceReconcileAttempt] | Unset):
        branch_run (ServiceInstallOverviewCommit | Unset):
        change_summary (SyncstatusReconcileChangeSummary | Unset):
        created_at (str | Unset):
        description (str | Unset):
        drift_kind (str | Unset):
        drifted_count (int | Unset):
        evidence (AppReconcileEvidence | Unset):
        finished_at (str | Unset):
        follow_up (bool | Unset):
        handoff_failed (bool | Unset):
        id (str | Unset):
        incoming (list[AppReconcileSource] | Unset):
        incoming_truncated (bool | Unset):
        input_changes (ServiceInstallReconcileRunInputChanges | Unset):
        inputs_id (str | Unset):
        output_changes (ServiceInstallReconcileRunOutputChanges | Unset):
        predecessor (str | Unset):
        restart_stage (int | Unset):
        stage (int | Unset):
        start_reason (str | Unset):
        started_at (str | Unset):
        status (str | Unset):
        trigger (str | Unset):
        workflow_id (str | Unset):
        workflows (list[ServiceInstallReconcileWorkflowRef] | Unset):
    """

    active: bool | Unset = UNSET
    actor_id: str | Unset = UNSET
    app_config_id: str | Unset = UNSET
    attempts: list[ServiceReconcileAttempt] | Unset = UNSET
    branch_run: ServiceInstallOverviewCommit | Unset = UNSET
    change_summary: SyncstatusReconcileChangeSummary | Unset = UNSET
    created_at: str | Unset = UNSET
    description: str | Unset = UNSET
    drift_kind: str | Unset = UNSET
    drifted_count: int | Unset = UNSET
    evidence: AppReconcileEvidence | Unset = UNSET
    finished_at: str | Unset = UNSET
    follow_up: bool | Unset = UNSET
    handoff_failed: bool | Unset = UNSET
    id: str | Unset = UNSET
    incoming: list[AppReconcileSource] | Unset = UNSET
    incoming_truncated: bool | Unset = UNSET
    input_changes: ServiceInstallReconcileRunInputChanges | Unset = UNSET
    inputs_id: str | Unset = UNSET
    output_changes: ServiceInstallReconcileRunOutputChanges | Unset = UNSET
    predecessor: str | Unset = UNSET
    restart_stage: int | Unset = UNSET
    stage: int | Unset = UNSET
    start_reason: str | Unset = UNSET
    started_at: str | Unset = UNSET
    status: str | Unset = UNSET
    trigger: str | Unset = UNSET
    workflow_id: str | Unset = UNSET
    workflows: list[ServiceInstallReconcileWorkflowRef] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        active = self.active

        actor_id = self.actor_id

        app_config_id = self.app_config_id

        attempts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attempts, Unset):
            attempts = []
            for attempts_item_data in self.attempts:
                attempts_item = attempts_item_data.to_dict()
                attempts.append(attempts_item)

        branch_run: dict[str, Any] | Unset = UNSET
        if not isinstance(self.branch_run, Unset):
            branch_run = self.branch_run.to_dict()

        change_summary: dict[str, Any] | Unset = UNSET
        if not isinstance(self.change_summary, Unset):
            change_summary = self.change_summary.to_dict()

        created_at = self.created_at

        description = self.description

        drift_kind = self.drift_kind

        drifted_count = self.drifted_count

        evidence: dict[str, Any] | Unset = UNSET
        if not isinstance(self.evidence, Unset):
            evidence = self.evidence.to_dict()

        finished_at = self.finished_at

        follow_up = self.follow_up

        handoff_failed = self.handoff_failed

        id = self.id

        incoming: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.incoming, Unset):
            incoming = []
            for incoming_item_data in self.incoming:
                incoming_item = incoming_item_data.to_dict()
                incoming.append(incoming_item)

        incoming_truncated = self.incoming_truncated

        input_changes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.input_changes, Unset):
            input_changes = self.input_changes.to_dict()

        inputs_id = self.inputs_id

        output_changes: dict[str, Any] | Unset = UNSET
        if not isinstance(self.output_changes, Unset):
            output_changes = self.output_changes.to_dict()

        predecessor = self.predecessor

        restart_stage = self.restart_stage

        stage = self.stage

        start_reason = self.start_reason

        started_at = self.started_at

        status = self.status

        trigger = self.trigger

        workflow_id = self.workflow_id

        workflows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.workflows, Unset):
            workflows = []
            for workflows_item_data in self.workflows:
                workflows_item = workflows_item_data.to_dict()
                workflows.append(workflows_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if active is not UNSET:
            field_dict["active"] = active
        if actor_id is not UNSET:
            field_dict["actor_id"] = actor_id
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if branch_run is not UNSET:
            field_dict["branch_run"] = branch_run
        if change_summary is not UNSET:
            field_dict["change_summary"] = change_summary
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if drift_kind is not UNSET:
            field_dict["drift_kind"] = drift_kind
        if drifted_count is not UNSET:
            field_dict["drifted_count"] = drifted_count
        if evidence is not UNSET:
            field_dict["evidence"] = evidence
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if follow_up is not UNSET:
            field_dict["follow_up"] = follow_up
        if handoff_failed is not UNSET:
            field_dict["handoff_failed"] = handoff_failed
        if id is not UNSET:
            field_dict["id"] = id
        if incoming is not UNSET:
            field_dict["incoming"] = incoming
        if incoming_truncated is not UNSET:
            field_dict["incoming_truncated"] = incoming_truncated
        if input_changes is not UNSET:
            field_dict["input_changes"] = input_changes
        if inputs_id is not UNSET:
            field_dict["inputs_id"] = inputs_id
        if output_changes is not UNSET:
            field_dict["output_changes"] = output_changes
        if predecessor is not UNSET:
            field_dict["predecessor"] = predecessor
        if restart_stage is not UNSET:
            field_dict["restart_stage"] = restart_stage
        if stage is not UNSET:
            field_dict["stage"] = stage
        if start_reason is not UNSET:
            field_dict["start_reason"] = start_reason
        if started_at is not UNSET:
            field_dict["started_at"] = started_at
        if status is not UNSET:
            field_dict["status"] = status
        if trigger is not UNSET:
            field_dict["trigger"] = trigger
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id
        if workflows is not UNSET:
            field_dict["workflows"] = workflows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_reconcile_evidence import AppReconcileEvidence  # noqa: PLC0415
        from ..models.app_reconcile_source import AppReconcileSource  # noqa: PLC0415
        from ..models.service_install_overview_commit import ServiceInstallOverviewCommit  # noqa: PLC0415
        from ..models.service_install_reconcile_run_input_changes import ServiceInstallReconcileRunInputChanges  # noqa: PLC0415
        from ..models.service_install_reconcile_run_output_changes import ServiceInstallReconcileRunOutputChanges  # noqa: PLC0415
        from ..models.service_install_reconcile_workflow_ref import ServiceInstallReconcileWorkflowRef  # noqa: PLC0415
        from ..models.service_reconcile_attempt import ServiceReconcileAttempt  # noqa: PLC0415
        from ..models.syncstatus_reconcile_change_summary import SyncstatusReconcileChangeSummary  # noqa: PLC0415

        d = dict(src_dict)
        active = d.pop("active", UNSET)

        actor_id = d.pop("actor_id", UNSET)

        app_config_id = d.pop("app_config_id", UNSET)

        _attempts = d.pop("attempts", UNSET)
        attempts: list[ServiceReconcileAttempt] | Unset = UNSET
        if _attempts is not UNSET:
            attempts = []
            for attempts_item_data in _attempts:
                attempts_item = ServiceReconcileAttempt.from_dict(attempts_item_data)

                attempts.append(attempts_item)

        _branch_run = d.pop("branch_run", UNSET)
        branch_run: ServiceInstallOverviewCommit | Unset
        if isinstance(_branch_run, Unset):
            branch_run = UNSET
        else:
            branch_run = ServiceInstallOverviewCommit.from_dict(_branch_run)

        _change_summary = d.pop("change_summary", UNSET)
        change_summary: SyncstatusReconcileChangeSummary | Unset
        if isinstance(_change_summary, Unset):
            change_summary = UNSET
        else:
            change_summary = SyncstatusReconcileChangeSummary.from_dict(_change_summary)

        created_at = d.pop("created_at", UNSET)

        description = d.pop("description", UNSET)

        drift_kind = d.pop("drift_kind", UNSET)

        drifted_count = d.pop("drifted_count", UNSET)

        _evidence = d.pop("evidence", UNSET)
        evidence: AppReconcileEvidence | Unset
        if isinstance(_evidence, Unset):
            evidence = UNSET
        else:
            evidence = AppReconcileEvidence.from_dict(_evidence)

        finished_at = d.pop("finished_at", UNSET)

        follow_up = d.pop("follow_up", UNSET)

        handoff_failed = d.pop("handoff_failed", UNSET)

        id = d.pop("id", UNSET)

        _incoming = d.pop("incoming", UNSET)
        incoming: list[AppReconcileSource] | Unset = UNSET
        if _incoming is not UNSET:
            incoming = []
            for incoming_item_data in _incoming:
                incoming_item = AppReconcileSource.from_dict(incoming_item_data)

                incoming.append(incoming_item)

        incoming_truncated = d.pop("incoming_truncated", UNSET)

        _input_changes = d.pop("input_changes", UNSET)
        input_changes: ServiceInstallReconcileRunInputChanges | Unset
        if isinstance(_input_changes, Unset):
            input_changes = UNSET
        else:
            input_changes = ServiceInstallReconcileRunInputChanges.from_dict(_input_changes)

        inputs_id = d.pop("inputs_id", UNSET)

        _output_changes = d.pop("output_changes", UNSET)
        output_changes: ServiceInstallReconcileRunOutputChanges | Unset
        if isinstance(_output_changes, Unset):
            output_changes = UNSET
        else:
            output_changes = ServiceInstallReconcileRunOutputChanges.from_dict(_output_changes)

        predecessor = d.pop("predecessor", UNSET)

        restart_stage = d.pop("restart_stage", UNSET)

        stage = d.pop("stage", UNSET)

        start_reason = d.pop("start_reason", UNSET)

        started_at = d.pop("started_at", UNSET)

        status = d.pop("status", UNSET)

        trigger = d.pop("trigger", UNSET)

        workflow_id = d.pop("workflow_id", UNSET)

        _workflows = d.pop("workflows", UNSET)
        workflows: list[ServiceInstallReconcileWorkflowRef] | Unset = UNSET
        if _workflows is not UNSET:
            workflows = []
            for workflows_item_data in _workflows:
                workflows_item = ServiceInstallReconcileWorkflowRef.from_dict(workflows_item_data)

                workflows.append(workflows_item)

        service_install_reconcile_run = cls(
            active=active,
            actor_id=actor_id,
            app_config_id=app_config_id,
            attempts=attempts,
            branch_run=branch_run,
            change_summary=change_summary,
            created_at=created_at,
            description=description,
            drift_kind=drift_kind,
            drifted_count=drifted_count,
            evidence=evidence,
            finished_at=finished_at,
            follow_up=follow_up,
            handoff_failed=handoff_failed,
            id=id,
            incoming=incoming,
            incoming_truncated=incoming_truncated,
            input_changes=input_changes,
            inputs_id=inputs_id,
            output_changes=output_changes,
            predecessor=predecessor,
            restart_stage=restart_stage,
            stage=stage,
            start_reason=start_reason,
            started_at=started_at,
            status=status,
            trigger=trigger,
            workflow_id=workflow_id,
            workflows=workflows,
        )

        service_install_reconcile_run.additional_properties = d
        return service_install_reconcile_run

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
