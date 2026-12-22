from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_install_app_branch_group_assignment_source import AppInstallAppBranchGroupAssignmentSource
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_app_branch import AppAppBranch
    from ..models.app_app_config_ref import AppAppConfigRef
    from ..models.app_app_runner_config import AppAppRunnerConfig
    from ..models.app_app_sandbox_config import AppAppSandboxConfig
    from ..models.app_aws_account import AppAWSAccount
    from ..models.app_azure_account import AppAzureAccount
    from ..models.app_cloud_connection import AppCloudConnection
    from ..models.app_drifted_object import AppDriftedObject
    from ..models.app_gcp_account import AppGCPAccount
    from ..models.app_install_action_workflow import AppInstallActionWorkflow
    from ..models.app_install_app_branch_connection import AppInstallAppBranchConnection
    from ..models.app_install_app_default_labels import AppInstallAppDefaultLabels
    from ..models.app_install_aws_marketplace_template import AppInstallAWSMarketplaceTemplate
    from ..models.app_install_cloud_platform_metadata import AppInstallCloudPlatformMetadata
    from ..models.app_install_component import AppInstallComponent
    from ..models.app_install_component_health_statuses import AppInstallComponentHealthStatuses
    from ..models.app_install_component_statuses import AppInstallComponentStatuses
    from ..models.app_install_config import AppInstallConfig
    from ..models.app_install_event import AppInstallEvent
    from ..models.app_install_inputs import AppInstallInputs
    from ..models.app_install_label_templates import AppInstallLabelTemplates
    from ..models.app_install_lifecycle_phase import AppInstallLifecyclePhase
    from ..models.app_install_links import AppInstallLinks
    from ..models.app_install_metadata import AppInstallMetadata
    from ..models.app_install_roles import AppInstallRoles
    from ..models.app_install_sandbox import AppInstallSandbox
    from ..models.app_install_sandbox_run import AppInstallSandboxRun
    from ..models.app_install_stack import AppInstallStack
    from ..models.app_install_state import AppInstallState
    from ..models.app_phone_home_auth_status import AppPhoneHomeAuthStatus
    from ..models.app_queue import AppQueue
    from ..models.app_workflow import AppWorkflow
    from ..models.github_com_nuonco_nuon_pkg_labels_labels import GithubComNuoncoNuonPkgLabelsLabels
    from ..models.sql_null_bool import SqlNullBool


T = TypeVar("T", bound="AppInstall")


@_attrs_define
class AppInstall:
    """
    Attributes:
        app_branch (AppAppBranch | Unset):
        app_branch_connections (list[AppInstallAppBranchConnection] | Unset):
        app_branch_group (str | Unset):
        app_branch_group_assignment_source (AppInstallAppBranchGroupAssignmentSource | Unset):
        app_branch_id (str | Unset):
        app_config_id (str | Unset):
        app_config_ref (AppAppConfigRef | Unset):
        app_default_labels (AppInstallAppDefaultLabels | Unset): AppDefaultLabels is the snapshot of the app's default
            labels applied to
            this install. It is the lock set for label mutation endpoints, and lets
            reconciliation tell a removed default apart from a user-set label.
        app_id (str | Unset):
        app_runner_config (AppAppRunnerConfig | Unset):
        app_sandbox_config (AppAppSandboxConfig | Unset):
        aws_account (AppAWSAccount | Unset):
        aws_marketplace_license_arn (str | Unset): AWSMarketplaceLicenseARN is the license AWS granted the buyer for a
            Marketplace install. It is recorded for reference; installs are still keyed
            by agreement ID.
        aws_marketplace_template (AppInstallAWSMarketplaceTemplate | Unset):
        azure_account (AppAzureAccount | Unset):
        cloud_connection (AppCloudConnection | Unset):
        cloud_connection_id (str | Unset):
        cloud_platform (str | Unset):
        cloud_platform_metadata (AppInstallCloudPlatformMetadata | Unset): CloudPlatformMetadata records the cloud
            account this install is expected to
            run in, and what it was observed running in. See the type for the trust model.
        component_health_statuses (AppInstallComponentHealthStatuses | Unset):
        component_statuses (AppInstallComponentStatuses | Unset):
        composite_component_status (str | Unset):
        composite_component_status_description (str | Unset):
        composite_health_status (str | Unset): CompositeHealthStatus is the live-health rollup of the install's
            components — a parallel axis to CompositeComponentStatus (deploy
            lifecycle), never merged with it. Empty until the component-health
            evaluator has produced verdicts.
        composite_health_status_description (str | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        drifted_objects (list[AppDriftedObject] | Unset):
        expected_account_id (str | Unset): Expected* coalesce the target identifier with the observed one, so callers
            get
            the strongest identifier available without caring which is set.
        expected_project_id (str | Unset):
        expected_subscription_id (str | Unset):
        gcp_account (AppGCPAccount | Unset):
        health_cluster_error (str | Unset): HealthClusterError is why component health cannot currently inspect the
            install's cluster, empty when it can. Install-level because it is one
            fact about the install rather than a property of any component.
        id (str | Unset):
        install_action_workflows (list[AppInstallActionWorkflow] | Unset):
        install_components (list[AppInstallComponent] | Unset):
        install_config (AppInstallConfig | Unset):
        install_events (list[AppInstallEvent] | Unset):
        install_inputs (list[AppInstallInputs] | Unset):
        install_number (int | Unset):
        install_roles (list[AppInstallRoles] | Unset): InstallRoles is a list of roles associated with that install at
            given app config ID
        install_sandbox_runs (list[AppInstallSandboxRun] | Unset):
        install_stack (AppInstallStack | Unset):
        install_states (list[AppInstallState] | Unset):
        label_templates (AppInstallLabelTemplates | Unset): LabelTemplates holds label values written with the .nuon
            interpolation
            syntax. Rendered values are materialized into Labels whenever install
            state changes, so downstream consumers (SQL label matching, subscription
            dispatch, pickers) only ever read literal values. NOTE: this comment ends
            up in the swagger spec, which swag executes as a Go text/template —
            literal moustaches here break spec generation.
        labels (GithubComNuoncoNuonPkgLabelsLabels | Unset):
        last_health_report_at (str | Unset): LastHealthReportAt is when a runner last reported component health. It is
            how the staleness sweep finds installs that went quiet without polling
            every install individually.
        lifecycle_phase (AppInstallLifecyclePhase | Unset):
        links (AppInstallLinks | Unset):
        metadata (AppInstallMetadata | Unset):
        name (str | Unset):
        phone_home_auth (AppPhoneHomeAuthStatus | Unset):
        queues (list[AppQueue] | Unset):
        reconcile_mode (str | Unset):
        runner_id (str | Unset):
        runner_status (str | Unset):
        runner_status_description (str | Unset):
        runner_type (str | Unset):
        sandbox (AppInstallSandbox | Unset):
        sandbox_health_message (str | Unset):
        sandbox_health_status (str | Unset): SandboxHealthStatus / SandboxHealthMessage are a denormalized rollup of the
            worst health across the sandbox-owned resources reported by the
            component-health engine, written on each ingest so every install read can
            surface a degraded sandbox without querying ClickHouse. Empty until the
            engine reports.
        sandbox_mode (SqlNullBool | Unset):
        sandbox_status (str | Unset):
        sandbox_status_description (str | Unset):
        updated_at (str | Unset):
        workflow_id (str | Unset): WorkflowID is populated by handlers that create a workflow. Not persisted.
        workflows (list[AppWorkflow] | Unset):
    """

    app_branch: AppAppBranch | Unset = UNSET
    app_branch_connections: list[AppInstallAppBranchConnection] | Unset = UNSET
    app_branch_group: str | Unset = UNSET
    app_branch_group_assignment_source: AppInstallAppBranchGroupAssignmentSource | Unset = UNSET
    app_branch_id: str | Unset = UNSET
    app_config_id: str | Unset = UNSET
    app_config_ref: AppAppConfigRef | Unset = UNSET
    app_default_labels: AppInstallAppDefaultLabels | Unset = UNSET
    app_id: str | Unset = UNSET
    app_runner_config: AppAppRunnerConfig | Unset = UNSET
    app_sandbox_config: AppAppSandboxConfig | Unset = UNSET
    aws_account: AppAWSAccount | Unset = UNSET
    aws_marketplace_license_arn: str | Unset = UNSET
    aws_marketplace_template: AppInstallAWSMarketplaceTemplate | Unset = UNSET
    azure_account: AppAzureAccount | Unset = UNSET
    cloud_connection: AppCloudConnection | Unset = UNSET
    cloud_connection_id: str | Unset = UNSET
    cloud_platform: str | Unset = UNSET
    cloud_platform_metadata: AppInstallCloudPlatformMetadata | Unset = UNSET
    component_health_statuses: AppInstallComponentHealthStatuses | Unset = UNSET
    component_statuses: AppInstallComponentStatuses | Unset = UNSET
    composite_component_status: str | Unset = UNSET
    composite_component_status_description: str | Unset = UNSET
    composite_health_status: str | Unset = UNSET
    composite_health_status_description: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    drifted_objects: list[AppDriftedObject] | Unset = UNSET
    expected_account_id: str | Unset = UNSET
    expected_project_id: str | Unset = UNSET
    expected_subscription_id: str | Unset = UNSET
    gcp_account: AppGCPAccount | Unset = UNSET
    health_cluster_error: str | Unset = UNSET
    id: str | Unset = UNSET
    install_action_workflows: list[AppInstallActionWorkflow] | Unset = UNSET
    install_components: list[AppInstallComponent] | Unset = UNSET
    install_config: AppInstallConfig | Unset = UNSET
    install_events: list[AppInstallEvent] | Unset = UNSET
    install_inputs: list[AppInstallInputs] | Unset = UNSET
    install_number: int | Unset = UNSET
    install_roles: list[AppInstallRoles] | Unset = UNSET
    install_sandbox_runs: list[AppInstallSandboxRun] | Unset = UNSET
    install_stack: AppInstallStack | Unset = UNSET
    install_states: list[AppInstallState] | Unset = UNSET
    label_templates: AppInstallLabelTemplates | Unset = UNSET
    labels: GithubComNuoncoNuonPkgLabelsLabels | Unset = UNSET
    last_health_report_at: str | Unset = UNSET
    lifecycle_phase: AppInstallLifecyclePhase | Unset = UNSET
    links: AppInstallLinks | Unset = UNSET
    metadata: AppInstallMetadata | Unset = UNSET
    name: str | Unset = UNSET
    phone_home_auth: AppPhoneHomeAuthStatus | Unset = UNSET
    queues: list[AppQueue] | Unset = UNSET
    reconcile_mode: str | Unset = UNSET
    runner_id: str | Unset = UNSET
    runner_status: str | Unset = UNSET
    runner_status_description: str | Unset = UNSET
    runner_type: str | Unset = UNSET
    sandbox: AppInstallSandbox | Unset = UNSET
    sandbox_health_message: str | Unset = UNSET
    sandbox_health_status: str | Unset = UNSET
    sandbox_mode: SqlNullBool | Unset = UNSET
    sandbox_status: str | Unset = UNSET
    sandbox_status_description: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    workflow_id: str | Unset = UNSET
    workflows: list[AppWorkflow] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_branch: dict[str, Any] | Unset = UNSET
        if not isinstance(self.app_branch, Unset):
            app_branch = self.app_branch.to_dict()

        app_branch_connections: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.app_branch_connections, Unset):
            app_branch_connections = []
            for app_branch_connections_item_data in self.app_branch_connections:
                app_branch_connections_item = app_branch_connections_item_data.to_dict()
                app_branch_connections.append(app_branch_connections_item)

        app_branch_group = self.app_branch_group

        app_branch_group_assignment_source: str | Unset = UNSET
        if not isinstance(self.app_branch_group_assignment_source, Unset):
            app_branch_group_assignment_source = self.app_branch_group_assignment_source.value

        app_branch_id = self.app_branch_id

        app_config_id = self.app_config_id

        app_config_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.app_config_ref, Unset):
            app_config_ref = self.app_config_ref.to_dict()

        app_default_labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.app_default_labels, Unset):
            app_default_labels = self.app_default_labels.to_dict()

        app_id = self.app_id

        app_runner_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.app_runner_config, Unset):
            app_runner_config = self.app_runner_config.to_dict()

        app_sandbox_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.app_sandbox_config, Unset):
            app_sandbox_config = self.app_sandbox_config.to_dict()

        aws_account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.aws_account, Unset):
            aws_account = self.aws_account.to_dict()

        aws_marketplace_license_arn = self.aws_marketplace_license_arn

        aws_marketplace_template: dict[str, Any] | Unset = UNSET
        if not isinstance(self.aws_marketplace_template, Unset):
            aws_marketplace_template = self.aws_marketplace_template.to_dict()

        azure_account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.azure_account, Unset):
            azure_account = self.azure_account.to_dict()

        cloud_connection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cloud_connection, Unset):
            cloud_connection = self.cloud_connection.to_dict()

        cloud_connection_id = self.cloud_connection_id

        cloud_platform = self.cloud_platform

        cloud_platform_metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.cloud_platform_metadata, Unset):
            cloud_platform_metadata = self.cloud_platform_metadata.to_dict()

        component_health_statuses: dict[str, Any] | Unset = UNSET
        if not isinstance(self.component_health_statuses, Unset):
            component_health_statuses = self.component_health_statuses.to_dict()

        component_statuses: dict[str, Any] | Unset = UNSET
        if not isinstance(self.component_statuses, Unset):
            component_statuses = self.component_statuses.to_dict()

        composite_component_status = self.composite_component_status

        composite_component_status_description = self.composite_component_status_description

        composite_health_status = self.composite_health_status

        composite_health_status_description = self.composite_health_status_description

        created_at = self.created_at

        created_by_id = self.created_by_id

        drifted_objects: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.drifted_objects, Unset):
            drifted_objects = []
            for drifted_objects_item_data in self.drifted_objects:
                drifted_objects_item = drifted_objects_item_data.to_dict()
                drifted_objects.append(drifted_objects_item)

        expected_account_id = self.expected_account_id

        expected_project_id = self.expected_project_id

        expected_subscription_id = self.expected_subscription_id

        gcp_account: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gcp_account, Unset):
            gcp_account = self.gcp_account.to_dict()

        health_cluster_error = self.health_cluster_error

        id = self.id

        install_action_workflows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.install_action_workflows, Unset):
            install_action_workflows = []
            for install_action_workflows_item_data in self.install_action_workflows:
                install_action_workflows_item = install_action_workflows_item_data.to_dict()
                install_action_workflows.append(install_action_workflows_item)

        install_components: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.install_components, Unset):
            install_components = []
            for install_components_item_data in self.install_components:
                install_components_item = install_components_item_data.to_dict()
                install_components.append(install_components_item)

        install_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.install_config, Unset):
            install_config = self.install_config.to_dict()

        install_events: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.install_events, Unset):
            install_events = []
            for install_events_item_data in self.install_events:
                install_events_item = install_events_item_data.to_dict()
                install_events.append(install_events_item)

        install_inputs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.install_inputs, Unset):
            install_inputs = []
            for install_inputs_item_data in self.install_inputs:
                install_inputs_item = install_inputs_item_data.to_dict()
                install_inputs.append(install_inputs_item)

        install_number = self.install_number

        install_roles: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.install_roles, Unset):
            install_roles = []
            for install_roles_item_data in self.install_roles:
                install_roles_item = install_roles_item_data.to_dict()
                install_roles.append(install_roles_item)

        install_sandbox_runs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.install_sandbox_runs, Unset):
            install_sandbox_runs = []
            for install_sandbox_runs_item_data in self.install_sandbox_runs:
                install_sandbox_runs_item = install_sandbox_runs_item_data.to_dict()
                install_sandbox_runs.append(install_sandbox_runs_item)

        install_stack: dict[str, Any] | Unset = UNSET
        if not isinstance(self.install_stack, Unset):
            install_stack = self.install_stack.to_dict()

        install_states: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.install_states, Unset):
            install_states = []
            for install_states_item_data in self.install_states:
                install_states_item = install_states_item_data.to_dict()
                install_states.append(install_states_item)

        label_templates: dict[str, Any] | Unset = UNSET
        if not isinstance(self.label_templates, Unset):
            label_templates = self.label_templates.to_dict()

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        last_health_report_at = self.last_health_report_at

        lifecycle_phase: dict[str, Any] | Unset = UNSET
        if not isinstance(self.lifecycle_phase, Unset):
            lifecycle_phase = self.lifecycle_phase.to_dict()

        links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = self.links.to_dict()

        metadata: dict[str, Any] | Unset = UNSET
        if not isinstance(self.metadata, Unset):
            metadata = self.metadata.to_dict()

        name = self.name

        phone_home_auth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.phone_home_auth, Unset):
            phone_home_auth = self.phone_home_auth.to_dict()

        queues: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.queues, Unset):
            queues = []
            for queues_item_data in self.queues:
                queues_item = queues_item_data.to_dict()
                queues.append(queues_item)

        reconcile_mode = self.reconcile_mode

        runner_id = self.runner_id

        runner_status = self.runner_status

        runner_status_description = self.runner_status_description

        runner_type = self.runner_type

        sandbox: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sandbox, Unset):
            sandbox = self.sandbox.to_dict()

        sandbox_health_message = self.sandbox_health_message

        sandbox_health_status = self.sandbox_health_status

        sandbox_mode: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sandbox_mode, Unset):
            sandbox_mode = self.sandbox_mode.to_dict()

        sandbox_status = self.sandbox_status

        sandbox_status_description = self.sandbox_status_description

        updated_at = self.updated_at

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
        if app_branch is not UNSET:
            field_dict["app_branch"] = app_branch
        if app_branch_connections is not UNSET:
            field_dict["app_branch_connections"] = app_branch_connections
        if app_branch_group is not UNSET:
            field_dict["app_branch_group"] = app_branch_group
        if app_branch_group_assignment_source is not UNSET:
            field_dict["app_branch_group_assignment_source"] = app_branch_group_assignment_source
        if app_branch_id is not UNSET:
            field_dict["app_branch_id"] = app_branch_id
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if app_config_ref is not UNSET:
            field_dict["app_config_ref"] = app_config_ref
        if app_default_labels is not UNSET:
            field_dict["app_default_labels"] = app_default_labels
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if app_runner_config is not UNSET:
            field_dict["app_runner_config"] = app_runner_config
        if app_sandbox_config is not UNSET:
            field_dict["app_sandbox_config"] = app_sandbox_config
        if aws_account is not UNSET:
            field_dict["aws_account"] = aws_account
        if aws_marketplace_license_arn is not UNSET:
            field_dict["aws_marketplace_license_arn"] = aws_marketplace_license_arn
        if aws_marketplace_template is not UNSET:
            field_dict["aws_marketplace_template"] = aws_marketplace_template
        if azure_account is not UNSET:
            field_dict["azure_account"] = azure_account
        if cloud_connection is not UNSET:
            field_dict["cloud_connection"] = cloud_connection
        if cloud_connection_id is not UNSET:
            field_dict["cloud_connection_id"] = cloud_connection_id
        if cloud_platform is not UNSET:
            field_dict["cloud_platform"] = cloud_platform
        if cloud_platform_metadata is not UNSET:
            field_dict["cloud_platform_metadata"] = cloud_platform_metadata
        if component_health_statuses is not UNSET:
            field_dict["component_health_statuses"] = component_health_statuses
        if component_statuses is not UNSET:
            field_dict["component_statuses"] = component_statuses
        if composite_component_status is not UNSET:
            field_dict["composite_component_status"] = composite_component_status
        if composite_component_status_description is not UNSET:
            field_dict["composite_component_status_description"] = composite_component_status_description
        if composite_health_status is not UNSET:
            field_dict["composite_health_status"] = composite_health_status
        if composite_health_status_description is not UNSET:
            field_dict["composite_health_status_description"] = composite_health_status_description
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if drifted_objects is not UNSET:
            field_dict["drifted_objects"] = drifted_objects
        if expected_account_id is not UNSET:
            field_dict["expected_account_id"] = expected_account_id
        if expected_project_id is not UNSET:
            field_dict["expected_project_id"] = expected_project_id
        if expected_subscription_id is not UNSET:
            field_dict["expected_subscription_id"] = expected_subscription_id
        if gcp_account is not UNSET:
            field_dict["gcp_account"] = gcp_account
        if health_cluster_error is not UNSET:
            field_dict["health_cluster_error"] = health_cluster_error
        if id is not UNSET:
            field_dict["id"] = id
        if install_action_workflows is not UNSET:
            field_dict["install_action_workflows"] = install_action_workflows
        if install_components is not UNSET:
            field_dict["install_components"] = install_components
        if install_config is not UNSET:
            field_dict["install_config"] = install_config
        if install_events is not UNSET:
            field_dict["install_events"] = install_events
        if install_inputs is not UNSET:
            field_dict["install_inputs"] = install_inputs
        if install_number is not UNSET:
            field_dict["install_number"] = install_number
        if install_roles is not UNSET:
            field_dict["install_roles"] = install_roles
        if install_sandbox_runs is not UNSET:
            field_dict["install_sandbox_runs"] = install_sandbox_runs
        if install_stack is not UNSET:
            field_dict["install_stack"] = install_stack
        if install_states is not UNSET:
            field_dict["install_states"] = install_states
        if label_templates is not UNSET:
            field_dict["label_templates"] = label_templates
        if labels is not UNSET:
            field_dict["labels"] = labels
        if last_health_report_at is not UNSET:
            field_dict["last_health_report_at"] = last_health_report_at
        if lifecycle_phase is not UNSET:
            field_dict["lifecycle_phase"] = lifecycle_phase
        if links is not UNSET:
            field_dict["links"] = links
        if metadata is not UNSET:
            field_dict["metadata"] = metadata
        if name is not UNSET:
            field_dict["name"] = name
        if phone_home_auth is not UNSET:
            field_dict["phone_home_auth"] = phone_home_auth
        if queues is not UNSET:
            field_dict["queues"] = queues
        if reconcile_mode is not UNSET:
            field_dict["reconcile_mode"] = reconcile_mode
        if runner_id is not UNSET:
            field_dict["runner_id"] = runner_id
        if runner_status is not UNSET:
            field_dict["runner_status"] = runner_status
        if runner_status_description is not UNSET:
            field_dict["runner_status_description"] = runner_status_description
        if runner_type is not UNSET:
            field_dict["runner_type"] = runner_type
        if sandbox is not UNSET:
            field_dict["sandbox"] = sandbox
        if sandbox_health_message is not UNSET:
            field_dict["sandbox_health_message"] = sandbox_health_message
        if sandbox_health_status is not UNSET:
            field_dict["sandbox_health_status"] = sandbox_health_status
        if sandbox_mode is not UNSET:
            field_dict["sandbox_mode"] = sandbox_mode
        if sandbox_status is not UNSET:
            field_dict["sandbox_status"] = sandbox_status
        if sandbox_status_description is not UNSET:
            field_dict["sandbox_status_description"] = sandbox_status_description
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if workflow_id is not UNSET:
            field_dict["workflow_id"] = workflow_id
        if workflows is not UNSET:
            field_dict["workflows"] = workflows

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_app_branch import AppAppBranch  # noqa: PLC0415
        from ..models.app_app_config_ref import AppAppConfigRef  # noqa: PLC0415
        from ..models.app_app_runner_config import AppAppRunnerConfig  # noqa: PLC0415
        from ..models.app_app_sandbox_config import AppAppSandboxConfig  # noqa: PLC0415
        from ..models.app_aws_account import AppAWSAccount  # noqa: PLC0415
        from ..models.app_azure_account import AppAzureAccount  # noqa: PLC0415
        from ..models.app_cloud_connection import AppCloudConnection  # noqa: PLC0415
        from ..models.app_drifted_object import AppDriftedObject  # noqa: PLC0415
        from ..models.app_gcp_account import AppGCPAccount  # noqa: PLC0415
        from ..models.app_install_action_workflow import AppInstallActionWorkflow  # noqa: PLC0415
        from ..models.app_install_app_branch_connection import AppInstallAppBranchConnection  # noqa: PLC0415
        from ..models.app_install_app_default_labels import AppInstallAppDefaultLabels  # noqa: PLC0415
        from ..models.app_install_aws_marketplace_template import AppInstallAWSMarketplaceTemplate  # noqa: PLC0415
        from ..models.app_install_cloud_platform_metadata import AppInstallCloudPlatformMetadata  # noqa: PLC0415
        from ..models.app_install_component import AppInstallComponent  # noqa: PLC0415
        from ..models.app_install_component_health_statuses import AppInstallComponentHealthStatuses  # noqa: PLC0415
        from ..models.app_install_component_statuses import AppInstallComponentStatuses  # noqa: PLC0415
        from ..models.app_install_config import AppInstallConfig  # noqa: PLC0415
        from ..models.app_install_event import AppInstallEvent  # noqa: PLC0415
        from ..models.app_install_inputs import AppInstallInputs  # noqa: PLC0415
        from ..models.app_install_label_templates import AppInstallLabelTemplates  # noqa: PLC0415
        from ..models.app_install_lifecycle_phase import AppInstallLifecyclePhase  # noqa: PLC0415
        from ..models.app_install_links import AppInstallLinks  # noqa: PLC0415
        from ..models.app_install_metadata import AppInstallMetadata  # noqa: PLC0415
        from ..models.app_install_roles import AppInstallRoles  # noqa: PLC0415
        from ..models.app_install_sandbox import AppInstallSandbox  # noqa: PLC0415
        from ..models.app_install_sandbox_run import AppInstallSandboxRun  # noqa: PLC0415
        from ..models.app_install_stack import AppInstallStack  # noqa: PLC0415
        from ..models.app_install_state import AppInstallState  # noqa: PLC0415
        from ..models.app_phone_home_auth_status import AppPhoneHomeAuthStatus  # noqa: PLC0415
        from ..models.app_queue import AppQueue  # noqa: PLC0415
        from ..models.app_workflow import AppWorkflow  # noqa: PLC0415
        from ..models.github_com_nuonco_nuon_pkg_labels_labels import GithubComNuoncoNuonPkgLabelsLabels  # noqa: PLC0415
        from ..models.sql_null_bool import SqlNullBool  # noqa: PLC0415

        d = dict(src_dict)
        _app_branch = d.pop("app_branch", UNSET)
        app_branch: AppAppBranch | Unset
        if isinstance(_app_branch, Unset):
            app_branch = UNSET
        else:
            app_branch = AppAppBranch.from_dict(_app_branch)

        _app_branch_connections = d.pop("app_branch_connections", UNSET)
        app_branch_connections: list[AppInstallAppBranchConnection] | Unset = UNSET
        if _app_branch_connections is not UNSET:
            app_branch_connections = []
            for app_branch_connections_item_data in _app_branch_connections:
                app_branch_connections_item = AppInstallAppBranchConnection.from_dict(app_branch_connections_item_data)

                app_branch_connections.append(app_branch_connections_item)

        app_branch_group = d.pop("app_branch_group", UNSET)

        _app_branch_group_assignment_source = d.pop("app_branch_group_assignment_source", UNSET)
        app_branch_group_assignment_source: AppInstallAppBranchGroupAssignmentSource | Unset
        if isinstance(_app_branch_group_assignment_source, Unset):
            app_branch_group_assignment_source = UNSET
        else:
            app_branch_group_assignment_source = AppInstallAppBranchGroupAssignmentSource(
                _app_branch_group_assignment_source
            )

        app_branch_id = d.pop("app_branch_id", UNSET)

        app_config_id = d.pop("app_config_id", UNSET)

        _app_config_ref = d.pop("app_config_ref", UNSET)
        app_config_ref: AppAppConfigRef | Unset
        if isinstance(_app_config_ref, Unset):
            app_config_ref = UNSET
        else:
            app_config_ref = AppAppConfigRef.from_dict(_app_config_ref)

        _app_default_labels = d.pop("app_default_labels", UNSET)
        app_default_labels: AppInstallAppDefaultLabels | Unset
        if isinstance(_app_default_labels, Unset):
            app_default_labels = UNSET
        else:
            app_default_labels = AppInstallAppDefaultLabels.from_dict(_app_default_labels)

        app_id = d.pop("app_id", UNSET)

        _app_runner_config = d.pop("app_runner_config", UNSET)
        app_runner_config: AppAppRunnerConfig | Unset
        if isinstance(_app_runner_config, Unset):
            app_runner_config = UNSET
        else:
            app_runner_config = AppAppRunnerConfig.from_dict(_app_runner_config)

        _app_sandbox_config = d.pop("app_sandbox_config", UNSET)
        app_sandbox_config: AppAppSandboxConfig | Unset
        if isinstance(_app_sandbox_config, Unset):
            app_sandbox_config = UNSET
        else:
            app_sandbox_config = AppAppSandboxConfig.from_dict(_app_sandbox_config)

        _aws_account = d.pop("aws_account", UNSET)
        aws_account: AppAWSAccount | Unset
        if isinstance(_aws_account, Unset):
            aws_account = UNSET
        else:
            aws_account = AppAWSAccount.from_dict(_aws_account)

        aws_marketplace_license_arn = d.pop("aws_marketplace_license_arn", UNSET)

        _aws_marketplace_template = d.pop("aws_marketplace_template", UNSET)
        aws_marketplace_template: AppInstallAWSMarketplaceTemplate | Unset
        if isinstance(_aws_marketplace_template, Unset):
            aws_marketplace_template = UNSET
        else:
            aws_marketplace_template = AppInstallAWSMarketplaceTemplate.from_dict(_aws_marketplace_template)

        _azure_account = d.pop("azure_account", UNSET)
        azure_account: AppAzureAccount | Unset
        if isinstance(_azure_account, Unset):
            azure_account = UNSET
        else:
            azure_account = AppAzureAccount.from_dict(_azure_account)

        _cloud_connection = d.pop("cloud_connection", UNSET)
        cloud_connection: AppCloudConnection | Unset
        if isinstance(_cloud_connection, Unset):
            cloud_connection = UNSET
        else:
            cloud_connection = AppCloudConnection.from_dict(_cloud_connection)

        cloud_connection_id = d.pop("cloud_connection_id", UNSET)

        cloud_platform = d.pop("cloud_platform", UNSET)

        _cloud_platform_metadata = d.pop("cloud_platform_metadata", UNSET)
        cloud_platform_metadata: AppInstallCloudPlatformMetadata | Unset
        if isinstance(_cloud_platform_metadata, Unset):
            cloud_platform_metadata = UNSET
        else:
            cloud_platform_metadata = AppInstallCloudPlatformMetadata.from_dict(_cloud_platform_metadata)

        _component_health_statuses = d.pop("component_health_statuses", UNSET)
        component_health_statuses: AppInstallComponentHealthStatuses | Unset
        if isinstance(_component_health_statuses, Unset):
            component_health_statuses = UNSET
        else:
            component_health_statuses = AppInstallComponentHealthStatuses.from_dict(_component_health_statuses)

        _component_statuses = d.pop("component_statuses", UNSET)
        component_statuses: AppInstallComponentStatuses | Unset
        if isinstance(_component_statuses, Unset):
            component_statuses = UNSET
        else:
            component_statuses = AppInstallComponentStatuses.from_dict(_component_statuses)

        composite_component_status = d.pop("composite_component_status", UNSET)

        composite_component_status_description = d.pop("composite_component_status_description", UNSET)

        composite_health_status = d.pop("composite_health_status", UNSET)

        composite_health_status_description = d.pop("composite_health_status_description", UNSET)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        _drifted_objects = d.pop("drifted_objects", UNSET)
        drifted_objects: list[AppDriftedObject] | Unset = UNSET
        if _drifted_objects is not UNSET:
            drifted_objects = []
            for drifted_objects_item_data in _drifted_objects:
                drifted_objects_item = AppDriftedObject.from_dict(drifted_objects_item_data)

                drifted_objects.append(drifted_objects_item)

        expected_account_id = d.pop("expected_account_id", UNSET)

        expected_project_id = d.pop("expected_project_id", UNSET)

        expected_subscription_id = d.pop("expected_subscription_id", UNSET)

        _gcp_account = d.pop("gcp_account", UNSET)
        gcp_account: AppGCPAccount | Unset
        if isinstance(_gcp_account, Unset):
            gcp_account = UNSET
        else:
            gcp_account = AppGCPAccount.from_dict(_gcp_account)

        health_cluster_error = d.pop("health_cluster_error", UNSET)

        id = d.pop("id", UNSET)

        _install_action_workflows = d.pop("install_action_workflows", UNSET)
        install_action_workflows: list[AppInstallActionWorkflow] | Unset = UNSET
        if _install_action_workflows is not UNSET:
            install_action_workflows = []
            for install_action_workflows_item_data in _install_action_workflows:
                install_action_workflows_item = AppInstallActionWorkflow.from_dict(install_action_workflows_item_data)

                install_action_workflows.append(install_action_workflows_item)

        _install_components = d.pop("install_components", UNSET)
        install_components: list[AppInstallComponent] | Unset = UNSET
        if _install_components is not UNSET:
            install_components = []
            for install_components_item_data in _install_components:
                install_components_item = AppInstallComponent.from_dict(install_components_item_data)

                install_components.append(install_components_item)

        _install_config = d.pop("install_config", UNSET)
        install_config: AppInstallConfig | Unset
        if isinstance(_install_config, Unset):
            install_config = UNSET
        else:
            install_config = AppInstallConfig.from_dict(_install_config)

        _install_events = d.pop("install_events", UNSET)
        install_events: list[AppInstallEvent] | Unset = UNSET
        if _install_events is not UNSET:
            install_events = []
            for install_events_item_data in _install_events:
                install_events_item = AppInstallEvent.from_dict(install_events_item_data)

                install_events.append(install_events_item)

        _install_inputs = d.pop("install_inputs", UNSET)
        install_inputs: list[AppInstallInputs] | Unset = UNSET
        if _install_inputs is not UNSET:
            install_inputs = []
            for install_inputs_item_data in _install_inputs:
                install_inputs_item = AppInstallInputs.from_dict(install_inputs_item_data)

                install_inputs.append(install_inputs_item)

        install_number = d.pop("install_number", UNSET)

        _install_roles = d.pop("install_roles", UNSET)
        install_roles: list[AppInstallRoles] | Unset = UNSET
        if _install_roles is not UNSET:
            install_roles = []
            for install_roles_item_data in _install_roles:
                install_roles_item = AppInstallRoles.from_dict(install_roles_item_data)

                install_roles.append(install_roles_item)

        _install_sandbox_runs = d.pop("install_sandbox_runs", UNSET)
        install_sandbox_runs: list[AppInstallSandboxRun] | Unset = UNSET
        if _install_sandbox_runs is not UNSET:
            install_sandbox_runs = []
            for install_sandbox_runs_item_data in _install_sandbox_runs:
                install_sandbox_runs_item = AppInstallSandboxRun.from_dict(install_sandbox_runs_item_data)

                install_sandbox_runs.append(install_sandbox_runs_item)

        _install_stack = d.pop("install_stack", UNSET)
        install_stack: AppInstallStack | Unset
        if isinstance(_install_stack, Unset):
            install_stack = UNSET
        else:
            install_stack = AppInstallStack.from_dict(_install_stack)

        _install_states = d.pop("install_states", UNSET)
        install_states: list[AppInstallState] | Unset = UNSET
        if _install_states is not UNSET:
            install_states = []
            for install_states_item_data in _install_states:
                install_states_item = AppInstallState.from_dict(install_states_item_data)

                install_states.append(install_states_item)

        _label_templates = d.pop("label_templates", UNSET)
        label_templates: AppInstallLabelTemplates | Unset
        if isinstance(_label_templates, Unset):
            label_templates = UNSET
        else:
            label_templates = AppInstallLabelTemplates.from_dict(_label_templates)

        _labels = d.pop("labels", UNSET)
        labels: GithubComNuoncoNuonPkgLabelsLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = GithubComNuoncoNuonPkgLabelsLabels.from_dict(_labels)

        last_health_report_at = d.pop("last_health_report_at", UNSET)

        _lifecycle_phase = d.pop("lifecycle_phase", UNSET)
        lifecycle_phase: AppInstallLifecyclePhase | Unset
        if isinstance(_lifecycle_phase, Unset):
            lifecycle_phase = UNSET
        else:
            lifecycle_phase = AppInstallLifecyclePhase.from_dict(_lifecycle_phase)

        _links = d.pop("links", UNSET)
        links: AppInstallLinks | Unset
        if isinstance(_links, Unset):
            links = UNSET
        else:
            links = AppInstallLinks.from_dict(_links)

        _metadata = d.pop("metadata", UNSET)
        metadata: AppInstallMetadata | Unset
        if isinstance(_metadata, Unset):
            metadata = UNSET
        else:
            metadata = AppInstallMetadata.from_dict(_metadata)

        name = d.pop("name", UNSET)

        _phone_home_auth = d.pop("phone_home_auth", UNSET)
        phone_home_auth: AppPhoneHomeAuthStatus | Unset
        if isinstance(_phone_home_auth, Unset):
            phone_home_auth = UNSET
        else:
            phone_home_auth = AppPhoneHomeAuthStatus.from_dict(_phone_home_auth)

        _queues = d.pop("queues", UNSET)
        queues: list[AppQueue] | Unset = UNSET
        if _queues is not UNSET:
            queues = []
            for queues_item_data in _queues:
                queues_item = AppQueue.from_dict(queues_item_data)

                queues.append(queues_item)

        reconcile_mode = d.pop("reconcile_mode", UNSET)

        runner_id = d.pop("runner_id", UNSET)

        runner_status = d.pop("runner_status", UNSET)

        runner_status_description = d.pop("runner_status_description", UNSET)

        runner_type = d.pop("runner_type", UNSET)

        _sandbox = d.pop("sandbox", UNSET)
        sandbox: AppInstallSandbox | Unset
        if isinstance(_sandbox, Unset):
            sandbox = UNSET
        else:
            sandbox = AppInstallSandbox.from_dict(_sandbox)

        sandbox_health_message = d.pop("sandbox_health_message", UNSET)

        sandbox_health_status = d.pop("sandbox_health_status", UNSET)

        _sandbox_mode = d.pop("sandbox_mode", UNSET)
        sandbox_mode: SqlNullBool | Unset
        if isinstance(_sandbox_mode, Unset):
            sandbox_mode = UNSET
        else:
            sandbox_mode = SqlNullBool.from_dict(_sandbox_mode)

        sandbox_status = d.pop("sandbox_status", UNSET)

        sandbox_status_description = d.pop("sandbox_status_description", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        workflow_id = d.pop("workflow_id", UNSET)

        _workflows = d.pop("workflows", UNSET)
        workflows: list[AppWorkflow] | Unset = UNSET
        if _workflows is not UNSET:
            workflows = []
            for workflows_item_data in _workflows:
                workflows_item = AppWorkflow.from_dict(workflows_item_data)

                workflows.append(workflows_item)

        app_install = cls(
            app_branch=app_branch,
            app_branch_connections=app_branch_connections,
            app_branch_group=app_branch_group,
            app_branch_group_assignment_source=app_branch_group_assignment_source,
            app_branch_id=app_branch_id,
            app_config_id=app_config_id,
            app_config_ref=app_config_ref,
            app_default_labels=app_default_labels,
            app_id=app_id,
            app_runner_config=app_runner_config,
            app_sandbox_config=app_sandbox_config,
            aws_account=aws_account,
            aws_marketplace_license_arn=aws_marketplace_license_arn,
            aws_marketplace_template=aws_marketplace_template,
            azure_account=azure_account,
            cloud_connection=cloud_connection,
            cloud_connection_id=cloud_connection_id,
            cloud_platform=cloud_platform,
            cloud_platform_metadata=cloud_platform_metadata,
            component_health_statuses=component_health_statuses,
            component_statuses=component_statuses,
            composite_component_status=composite_component_status,
            composite_component_status_description=composite_component_status_description,
            composite_health_status=composite_health_status,
            composite_health_status_description=composite_health_status_description,
            created_at=created_at,
            created_by_id=created_by_id,
            drifted_objects=drifted_objects,
            expected_account_id=expected_account_id,
            expected_project_id=expected_project_id,
            expected_subscription_id=expected_subscription_id,
            gcp_account=gcp_account,
            health_cluster_error=health_cluster_error,
            id=id,
            install_action_workflows=install_action_workflows,
            install_components=install_components,
            install_config=install_config,
            install_events=install_events,
            install_inputs=install_inputs,
            install_number=install_number,
            install_roles=install_roles,
            install_sandbox_runs=install_sandbox_runs,
            install_stack=install_stack,
            install_states=install_states,
            label_templates=label_templates,
            labels=labels,
            last_health_report_at=last_health_report_at,
            lifecycle_phase=lifecycle_phase,
            links=links,
            metadata=metadata,
            name=name,
            phone_home_auth=phone_home_auth,
            queues=queues,
            reconcile_mode=reconcile_mode,
            runner_id=runner_id,
            runner_status=runner_status,
            runner_status_description=runner_status_description,
            runner_type=runner_type,
            sandbox=sandbox,
            sandbox_health_message=sandbox_health_message,
            sandbox_health_status=sandbox_health_status,
            sandbox_mode=sandbox_mode,
            sandbox_status=sandbox_status,
            sandbox_status_description=sandbox_status_description,
            updated_at=updated_at,
            workflow_id=workflow_id,
            workflows=workflows,
        )

        app_install.additional_properties = d
        return app_install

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
