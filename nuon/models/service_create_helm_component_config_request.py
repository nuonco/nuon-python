from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_connected_github_vcs_config_request import ServiceConnectedGithubVCSConfigRequest
    from ..models.service_create_helm_component_config_request_operation_roles import (
        ServiceCreateHelmComponentConfigRequestOperationRoles,
    )
    from ..models.service_create_helm_component_config_request_values import (
        ServiceCreateHelmComponentConfigRequestValues,
    )
    from ..models.service_health_probe_request import ServiceHealthProbeRequest
    from ..models.service_helm_repo_config_request import ServiceHelmRepoConfigRequest
    from ..models.service_public_git_vcs_config_request import ServicePublicGitVCSConfigRequest


T = TypeVar("T", bound="ServiceCreateHelmComponentConfigRequest")


@_attrs_define
class ServiceCreateHelmComponentConfigRequest:
    """
    Attributes:
        chart_name (str):
        values (ServiceCreateHelmComponentConfigRequestValues):
        app_config_id (str | Unset):
        auto_approve_on_policies_passing (bool | Unset):
        build_timeout (str | Unset): Duration string for build operations (e.g., "10m", "30m")
        checksum (str | Unset):
        connected_github_vcs_config (ServiceConnectedGithubVCSConfigRequest | Unset):
        create_namespace (bool | None | Unset):
        default_enabled (bool | Unset):
        dependencies (list[str] | Unset):
        deploy_timeout (str | Unset): Duration string for deploy operations (e.g., "30m", "1h")
        drift_schedule (str | Unset):
        health_block_deploy (bool | None | Unset):
        health_enabled (bool | None | Unset):
        health_probes (list[ServiceHealthProbeRequest] | Unset):
        health_required_checks (list[str] | Unset):
        health_stabilization_window (str | Unset): Duration string for the health stabilization window (e.g., "3m")
        helm_repo_config (ServiceHelmRepoConfigRequest | Unset):
        kubernetes_context (str | Unset):
        max_auto_retries (int | Unset):
        namespace (str | Unset):
        operation_roles (ServiceCreateHelmComponentConfigRequestOperationRoles | Unset):
        public_git_vcs_config (ServicePublicGitVCSConfigRequest | Unset):
        references (list[str] | Unset):
        skip_crds (bool | Unset):
        skip_noops (bool | Unset):
        storage_driver (str | Unset):
        take_ownership (bool | Unset):
        toggleable (bool | Unset):
        values_files (list[str] | Unset):
    """

    chart_name: str
    values: ServiceCreateHelmComponentConfigRequestValues
    app_config_id: str | Unset = UNSET
    auto_approve_on_policies_passing: bool | Unset = UNSET
    build_timeout: str | Unset = UNSET
    checksum: str | Unset = UNSET
    connected_github_vcs_config: ServiceConnectedGithubVCSConfigRequest | Unset = UNSET
    create_namespace: bool | None | Unset = UNSET
    default_enabled: bool | Unset = UNSET
    dependencies: list[str] | Unset = UNSET
    deploy_timeout: str | Unset = UNSET
    drift_schedule: str | Unset = UNSET
    health_block_deploy: bool | None | Unset = UNSET
    health_enabled: bool | None | Unset = UNSET
    health_probes: list[ServiceHealthProbeRequest] | Unset = UNSET
    health_required_checks: list[str] | Unset = UNSET
    health_stabilization_window: str | Unset = UNSET
    helm_repo_config: ServiceHelmRepoConfigRequest | Unset = UNSET
    kubernetes_context: str | Unset = UNSET
    max_auto_retries: int | Unset = UNSET
    namespace: str | Unset = UNSET
    operation_roles: ServiceCreateHelmComponentConfigRequestOperationRoles | Unset = UNSET
    public_git_vcs_config: ServicePublicGitVCSConfigRequest | Unset = UNSET
    references: list[str] | Unset = UNSET
    skip_crds: bool | Unset = UNSET
    skip_noops: bool | Unset = UNSET
    storage_driver: str | Unset = UNSET
    take_ownership: bool | Unset = UNSET
    toggleable: bool | Unset = UNSET
    values_files: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        chart_name = self.chart_name

        values = self.values.to_dict()

        app_config_id = self.app_config_id

        auto_approve_on_policies_passing = self.auto_approve_on_policies_passing

        build_timeout = self.build_timeout

        checksum = self.checksum

        connected_github_vcs_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.connected_github_vcs_config, Unset):
            connected_github_vcs_config = self.connected_github_vcs_config.to_dict()

        create_namespace: bool | None | Unset
        if isinstance(self.create_namespace, Unset):
            create_namespace = UNSET
        else:
            create_namespace = self.create_namespace

        default_enabled = self.default_enabled

        dependencies: list[str] | Unset = UNSET
        if not isinstance(self.dependencies, Unset):
            dependencies = self.dependencies

        deploy_timeout = self.deploy_timeout

        drift_schedule = self.drift_schedule

        health_block_deploy: bool | None | Unset
        if isinstance(self.health_block_deploy, Unset):
            health_block_deploy = UNSET
        else:
            health_block_deploy = self.health_block_deploy

        health_enabled: bool | None | Unset
        if isinstance(self.health_enabled, Unset):
            health_enabled = UNSET
        else:
            health_enabled = self.health_enabled

        health_probes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.health_probes, Unset):
            health_probes = []
            for health_probes_item_data in self.health_probes:
                health_probes_item = health_probes_item_data.to_dict()
                health_probes.append(health_probes_item)

        health_required_checks: list[str] | Unset = UNSET
        if not isinstance(self.health_required_checks, Unset):
            health_required_checks = self.health_required_checks

        health_stabilization_window = self.health_stabilization_window

        helm_repo_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.helm_repo_config, Unset):
            helm_repo_config = self.helm_repo_config.to_dict()

        kubernetes_context = self.kubernetes_context

        max_auto_retries = self.max_auto_retries

        namespace = self.namespace

        operation_roles: dict[str, Any] | Unset = UNSET
        if not isinstance(self.operation_roles, Unset):
            operation_roles = self.operation_roles.to_dict()

        public_git_vcs_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.public_git_vcs_config, Unset):
            public_git_vcs_config = self.public_git_vcs_config.to_dict()

        references: list[str] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = self.references

        skip_crds = self.skip_crds

        skip_noops = self.skip_noops

        storage_driver = self.storage_driver

        take_ownership = self.take_ownership

        toggleable = self.toggleable

        values_files: list[str] | Unset = UNSET
        if not isinstance(self.values_files, Unset):
            values_files = self.values_files

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "chart_name": chart_name,
                "values": values,
            }
        )
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if auto_approve_on_policies_passing is not UNSET:
            field_dict["auto_approve_on_policies_passing"] = auto_approve_on_policies_passing
        if build_timeout is not UNSET:
            field_dict["build_timeout"] = build_timeout
        if checksum is not UNSET:
            field_dict["checksum"] = checksum
        if connected_github_vcs_config is not UNSET:
            field_dict["connected_github_vcs_config"] = connected_github_vcs_config
        if create_namespace is not UNSET:
            field_dict["create_namespace"] = create_namespace
        if default_enabled is not UNSET:
            field_dict["default_enabled"] = default_enabled
        if dependencies is not UNSET:
            field_dict["dependencies"] = dependencies
        if deploy_timeout is not UNSET:
            field_dict["deploy_timeout"] = deploy_timeout
        if drift_schedule is not UNSET:
            field_dict["drift_schedule"] = drift_schedule
        if health_block_deploy is not UNSET:
            field_dict["health_block_deploy"] = health_block_deploy
        if health_enabled is not UNSET:
            field_dict["health_enabled"] = health_enabled
        if health_probes is not UNSET:
            field_dict["health_probes"] = health_probes
        if health_required_checks is not UNSET:
            field_dict["health_required_checks"] = health_required_checks
        if health_stabilization_window is not UNSET:
            field_dict["health_stabilization_window"] = health_stabilization_window
        if helm_repo_config is not UNSET:
            field_dict["helm_repo_config"] = helm_repo_config
        if kubernetes_context is not UNSET:
            field_dict["kubernetes_context"] = kubernetes_context
        if max_auto_retries is not UNSET:
            field_dict["max_auto_retries"] = max_auto_retries
        if namespace is not UNSET:
            field_dict["namespace"] = namespace
        if operation_roles is not UNSET:
            field_dict["operation_roles"] = operation_roles
        if public_git_vcs_config is not UNSET:
            field_dict["public_git_vcs_config"] = public_git_vcs_config
        if references is not UNSET:
            field_dict["references"] = references
        if skip_crds is not UNSET:
            field_dict["skip_crds"] = skip_crds
        if skip_noops is not UNSET:
            field_dict["skip_noops"] = skip_noops
        if storage_driver is not UNSET:
            field_dict["storage_driver"] = storage_driver
        if take_ownership is not UNSET:
            field_dict["take_ownership"] = take_ownership
        if toggleable is not UNSET:
            field_dict["toggleable"] = toggleable
        if values_files is not UNSET:
            field_dict["values_files"] = values_files

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_connected_github_vcs_config_request import ServiceConnectedGithubVCSConfigRequest  # noqa: PLC0415
        from ..models.service_create_helm_component_config_request_operation_roles import (
            ServiceCreateHelmComponentConfigRequestOperationRoles,  # noqa: PLC0415
        )
        from ..models.service_create_helm_component_config_request_values import (
            ServiceCreateHelmComponentConfigRequestValues,  # noqa: PLC0415
        )
        from ..models.service_health_probe_request import ServiceHealthProbeRequest  # noqa: PLC0415
        from ..models.service_helm_repo_config_request import ServiceHelmRepoConfigRequest  # noqa: PLC0415
        from ..models.service_public_git_vcs_config_request import ServicePublicGitVCSConfigRequest  # noqa: PLC0415

        d = dict(src_dict)
        chart_name = d.pop("chart_name")

        values = ServiceCreateHelmComponentConfigRequestValues.from_dict(d.pop("values"))

        app_config_id = d.pop("app_config_id", UNSET)

        auto_approve_on_policies_passing = d.pop("auto_approve_on_policies_passing", UNSET)

        build_timeout = d.pop("build_timeout", UNSET)

        checksum = d.pop("checksum", UNSET)

        _connected_github_vcs_config = d.pop("connected_github_vcs_config", UNSET)
        connected_github_vcs_config: ServiceConnectedGithubVCSConfigRequest | Unset
        if isinstance(_connected_github_vcs_config, Unset):
            connected_github_vcs_config = UNSET
        else:
            connected_github_vcs_config = ServiceConnectedGithubVCSConfigRequest.from_dict(_connected_github_vcs_config)

        def _parse_create_namespace(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        create_namespace = _parse_create_namespace(d.pop("create_namespace", UNSET))

        default_enabled = d.pop("default_enabled", UNSET)

        dependencies = cast(list[str], d.pop("dependencies", UNSET))

        deploy_timeout = d.pop("deploy_timeout", UNSET)

        drift_schedule = d.pop("drift_schedule", UNSET)

        def _parse_health_block_deploy(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        health_block_deploy = _parse_health_block_deploy(d.pop("health_block_deploy", UNSET))

        def _parse_health_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        health_enabled = _parse_health_enabled(d.pop("health_enabled", UNSET))

        _health_probes = d.pop("health_probes", UNSET)
        health_probes: list[ServiceHealthProbeRequest] | Unset = UNSET
        if _health_probes is not UNSET:
            health_probes = []
            for health_probes_item_data in _health_probes:
                health_probes_item = ServiceHealthProbeRequest.from_dict(health_probes_item_data)

                health_probes.append(health_probes_item)

        health_required_checks = cast(list[str], d.pop("health_required_checks", UNSET))

        health_stabilization_window = d.pop("health_stabilization_window", UNSET)

        _helm_repo_config = d.pop("helm_repo_config", UNSET)
        helm_repo_config: ServiceHelmRepoConfigRequest | Unset
        if isinstance(_helm_repo_config, Unset):
            helm_repo_config = UNSET
        else:
            helm_repo_config = ServiceHelmRepoConfigRequest.from_dict(_helm_repo_config)

        kubernetes_context = d.pop("kubernetes_context", UNSET)

        max_auto_retries = d.pop("max_auto_retries", UNSET)

        namespace = d.pop("namespace", UNSET)

        _operation_roles = d.pop("operation_roles", UNSET)
        operation_roles: ServiceCreateHelmComponentConfigRequestOperationRoles | Unset
        if isinstance(_operation_roles, Unset):
            operation_roles = UNSET
        else:
            operation_roles = ServiceCreateHelmComponentConfigRequestOperationRoles.from_dict(_operation_roles)

        _public_git_vcs_config = d.pop("public_git_vcs_config", UNSET)
        public_git_vcs_config: ServicePublicGitVCSConfigRequest | Unset
        if isinstance(_public_git_vcs_config, Unset):
            public_git_vcs_config = UNSET
        else:
            public_git_vcs_config = ServicePublicGitVCSConfigRequest.from_dict(_public_git_vcs_config)

        references = cast(list[str], d.pop("references", UNSET))

        skip_crds = d.pop("skip_crds", UNSET)

        skip_noops = d.pop("skip_noops", UNSET)

        storage_driver = d.pop("storage_driver", UNSET)

        take_ownership = d.pop("take_ownership", UNSET)

        toggleable = d.pop("toggleable", UNSET)

        values_files = cast(list[str], d.pop("values_files", UNSET))

        service_create_helm_component_config_request = cls(
            chart_name=chart_name,
            values=values,
            app_config_id=app_config_id,
            auto_approve_on_policies_passing=auto_approve_on_policies_passing,
            build_timeout=build_timeout,
            checksum=checksum,
            connected_github_vcs_config=connected_github_vcs_config,
            create_namespace=create_namespace,
            default_enabled=default_enabled,
            dependencies=dependencies,
            deploy_timeout=deploy_timeout,
            drift_schedule=drift_schedule,
            health_block_deploy=health_block_deploy,
            health_enabled=health_enabled,
            health_probes=health_probes,
            health_required_checks=health_required_checks,
            health_stabilization_window=health_stabilization_window,
            helm_repo_config=helm_repo_config,
            kubernetes_context=kubernetes_context,
            max_auto_retries=max_auto_retries,
            namespace=namespace,
            operation_roles=operation_roles,
            public_git_vcs_config=public_git_vcs_config,
            references=references,
            skip_crds=skip_crds,
            skip_noops=skip_noops,
            storage_driver=storage_driver,
            take_ownership=take_ownership,
            toggleable=toggleable,
            values_files=values_files,
        )

        service_create_helm_component_config_request.additional_properties = d
        return service_create_helm_component_config_request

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
