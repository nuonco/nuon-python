from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_account import AppAccount
    from ..models.app_app_branch_run import AppAppBranchRun
    from ..models.app_composite_status import AppCompositeStatus
    from ..models.app_log_stream import AppLogStream
    from ..models.app_runner_job import AppRunnerJob
    from ..models.app_vcs_connection_commit import AppVCSConnectionCommit
    from ..models.compositeerrors_composite_error_data import CompositeerrorsCompositeErrorData
    from ..models.sourceidentity_identity import SourceidentityIdentity


T = TypeVar("T", bound="AppAppSandboxBuild")


@_attrs_define
class AppAppSandboxBuild:
    """
    Attributes:
        app_branch_id (str | Unset):
        app_branch_run (AppAppBranchRun | Unset):
        app_branch_run_id (str | Unset):
        app_config_id (str | Unset):
        app_id (str | Unset):
        app_sandbox_config_id (str | Unset):
        checksum (str | Unset):
        composite_error (CompositeerrorsCompositeErrorData | Unset):
        created_at (str | Unset):
        created_by (AppAccount | Unset):
        created_by_id (str | Unset):
        id (str | Unset):
        log_stream (AppLogStream | Unset):
        marketplace_digest (str | Unset):
        marketplace_repository (str | Unset):
        runner_job (AppRunnerJob | Unset):
        source_checksum (str | Unset):
        source_identity (SourceidentityIdentity | Unset):
        status (str | Unset):
        status_description (str | Unset):
        status_v2 (AppCompositeStatus | Unset):
        updated_at (str | Unset):
        vcs_connection_commit (AppVCSConnectionCommit | Unset):
        vcs_connection_commit_id (str | Unset):
    """

    app_branch_id: str | Unset = UNSET
    app_branch_run: AppAppBranchRun | Unset = UNSET
    app_branch_run_id: str | Unset = UNSET
    app_config_id: str | Unset = UNSET
    app_id: str | Unset = UNSET
    app_sandbox_config_id: str | Unset = UNSET
    checksum: str | Unset = UNSET
    composite_error: CompositeerrorsCompositeErrorData | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by: AppAccount | Unset = UNSET
    created_by_id: str | Unset = UNSET
    id: str | Unset = UNSET
    log_stream: AppLogStream | Unset = UNSET
    marketplace_digest: str | Unset = UNSET
    marketplace_repository: str | Unset = UNSET
    runner_job: AppRunnerJob | Unset = UNSET
    source_checksum: str | Unset = UNSET
    source_identity: SourceidentityIdentity | Unset = UNSET
    status: str | Unset = UNSET
    status_description: str | Unset = UNSET
    status_v2: AppCompositeStatus | Unset = UNSET
    updated_at: str | Unset = UNSET
    vcs_connection_commit: AppVCSConnectionCommit | Unset = UNSET
    vcs_connection_commit_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_branch_id = self.app_branch_id

        app_branch_run: dict[str, Any] | Unset = UNSET
        if not isinstance(self.app_branch_run, Unset):
            app_branch_run = self.app_branch_run.to_dict()

        app_branch_run_id = self.app_branch_run_id

        app_config_id = self.app_config_id

        app_id = self.app_id

        app_sandbox_config_id = self.app_sandbox_config_id

        checksum = self.checksum

        composite_error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.composite_error, Unset):
            composite_error = self.composite_error.to_dict()

        created_at = self.created_at

        created_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.created_by, Unset):
            created_by = self.created_by.to_dict()

        created_by_id = self.created_by_id

        id = self.id

        log_stream: dict[str, Any] | Unset = UNSET
        if not isinstance(self.log_stream, Unset):
            log_stream = self.log_stream.to_dict()

        marketplace_digest = self.marketplace_digest

        marketplace_repository = self.marketplace_repository

        runner_job: dict[str, Any] | Unset = UNSET
        if not isinstance(self.runner_job, Unset):
            runner_job = self.runner_job.to_dict()

        source_checksum = self.source_checksum

        source_identity: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_identity, Unset):
            source_identity = self.source_identity.to_dict()

        status = self.status

        status_description = self.status_description

        status_v2: dict[str, Any] | Unset = UNSET
        if not isinstance(self.status_v2, Unset):
            status_v2 = self.status_v2.to_dict()

        updated_at = self.updated_at

        vcs_connection_commit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vcs_connection_commit, Unset):
            vcs_connection_commit = self.vcs_connection_commit.to_dict()

        vcs_connection_commit_id = self.vcs_connection_commit_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_branch_id is not UNSET:
            field_dict["app_branch_id"] = app_branch_id
        if app_branch_run is not UNSET:
            field_dict["app_branch_run"] = app_branch_run
        if app_branch_run_id is not UNSET:
            field_dict["app_branch_run_id"] = app_branch_run_id
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if app_sandbox_config_id is not UNSET:
            field_dict["app_sandbox_config_id"] = app_sandbox_config_id
        if checksum is not UNSET:
            field_dict["checksum"] = checksum
        if composite_error is not UNSET:
            field_dict["composite_error"] = composite_error
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by is not UNSET:
            field_dict["created_by"] = created_by
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if id is not UNSET:
            field_dict["id"] = id
        if log_stream is not UNSET:
            field_dict["log_stream"] = log_stream
        if marketplace_digest is not UNSET:
            field_dict["marketplace_digest"] = marketplace_digest
        if marketplace_repository is not UNSET:
            field_dict["marketplace_repository"] = marketplace_repository
        if runner_job is not UNSET:
            field_dict["runner_job"] = runner_job
        if source_checksum is not UNSET:
            field_dict["source_checksum"] = source_checksum
        if source_identity is not UNSET:
            field_dict["source_identity"] = source_identity
        if status is not UNSET:
            field_dict["status"] = status
        if status_description is not UNSET:
            field_dict["status_description"] = status_description
        if status_v2 is not UNSET:
            field_dict["status_v2"] = status_v2
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if vcs_connection_commit is not UNSET:
            field_dict["vcs_connection_commit"] = vcs_connection_commit
        if vcs_connection_commit_id is not UNSET:
            field_dict["vcs_connection_commit_id"] = vcs_connection_commit_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_account import AppAccount  # noqa: PLC0415
        from ..models.app_app_branch_run import AppAppBranchRun  # noqa: PLC0415
        from ..models.app_composite_status import AppCompositeStatus  # noqa: PLC0415
        from ..models.app_log_stream import AppLogStream  # noqa: PLC0415
        from ..models.app_runner_job import AppRunnerJob  # noqa: PLC0415
        from ..models.app_vcs_connection_commit import AppVCSConnectionCommit  # noqa: PLC0415
        from ..models.compositeerrors_composite_error_data import CompositeerrorsCompositeErrorData  # noqa: PLC0415
        from ..models.sourceidentity_identity import SourceidentityIdentity  # noqa: PLC0415

        d = dict(src_dict)
        app_branch_id = d.pop("app_branch_id", UNSET)

        _app_branch_run = d.pop("app_branch_run", UNSET)
        app_branch_run: AppAppBranchRun | Unset
        if isinstance(_app_branch_run, Unset):
            app_branch_run = UNSET
        else:
            app_branch_run = AppAppBranchRun.from_dict(_app_branch_run)

        app_branch_run_id = d.pop("app_branch_run_id", UNSET)

        app_config_id = d.pop("app_config_id", UNSET)

        app_id = d.pop("app_id", UNSET)

        app_sandbox_config_id = d.pop("app_sandbox_config_id", UNSET)

        checksum = d.pop("checksum", UNSET)

        _composite_error = d.pop("composite_error", UNSET)
        composite_error: CompositeerrorsCompositeErrorData | Unset
        if isinstance(_composite_error, Unset):
            composite_error = UNSET
        else:
            composite_error = CompositeerrorsCompositeErrorData.from_dict(_composite_error)

        created_at = d.pop("created_at", UNSET)

        _created_by = d.pop("created_by", UNSET)
        created_by: AppAccount | Unset
        if isinstance(_created_by, Unset):
            created_by = UNSET
        else:
            created_by = AppAccount.from_dict(_created_by)

        created_by_id = d.pop("created_by_id", UNSET)

        id = d.pop("id", UNSET)

        _log_stream = d.pop("log_stream", UNSET)
        log_stream: AppLogStream | Unset
        if isinstance(_log_stream, Unset):
            log_stream = UNSET
        else:
            log_stream = AppLogStream.from_dict(_log_stream)

        marketplace_digest = d.pop("marketplace_digest", UNSET)

        marketplace_repository = d.pop("marketplace_repository", UNSET)

        _runner_job = d.pop("runner_job", UNSET)
        runner_job: AppRunnerJob | Unset
        if isinstance(_runner_job, Unset):
            runner_job = UNSET
        else:
            runner_job = AppRunnerJob.from_dict(_runner_job)

        source_checksum = d.pop("source_checksum", UNSET)

        _source_identity = d.pop("source_identity", UNSET)
        source_identity: SourceidentityIdentity | Unset
        if isinstance(_source_identity, Unset):
            source_identity = UNSET
        else:
            source_identity = SourceidentityIdentity.from_dict(_source_identity)

        status = d.pop("status", UNSET)

        status_description = d.pop("status_description", UNSET)

        _status_v2 = d.pop("status_v2", UNSET)
        status_v2: AppCompositeStatus | Unset
        if isinstance(_status_v2, Unset):
            status_v2 = UNSET
        else:
            status_v2 = AppCompositeStatus.from_dict(_status_v2)

        updated_at = d.pop("updated_at", UNSET)

        _vcs_connection_commit = d.pop("vcs_connection_commit", UNSET)
        vcs_connection_commit: AppVCSConnectionCommit | Unset
        if isinstance(_vcs_connection_commit, Unset):
            vcs_connection_commit = UNSET
        else:
            vcs_connection_commit = AppVCSConnectionCommit.from_dict(_vcs_connection_commit)

        vcs_connection_commit_id = d.pop("vcs_connection_commit_id", UNSET)

        app_app_sandbox_build = cls(
            app_branch_id=app_branch_id,
            app_branch_run=app_branch_run,
            app_branch_run_id=app_branch_run_id,
            app_config_id=app_config_id,
            app_id=app_id,
            app_sandbox_config_id=app_sandbox_config_id,
            checksum=checksum,
            composite_error=composite_error,
            created_at=created_at,
            created_by=created_by,
            created_by_id=created_by_id,
            id=id,
            log_stream=log_stream,
            marketplace_digest=marketplace_digest,
            marketplace_repository=marketplace_repository,
            runner_job=runner_job,
            source_checksum=source_checksum,
            source_identity=source_identity,
            status=status,
            status_description=status_description,
            status_v2=status_v2,
            updated_at=updated_at,
            vcs_connection_commit=vcs_connection_commit,
            vcs_connection_commit_id=vcs_connection_commit_id,
        )

        app_app_sandbox_build.additional_properties = d
        return app_app_sandbox_build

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
