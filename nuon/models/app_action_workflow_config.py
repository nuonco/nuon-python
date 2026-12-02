from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_action_workflow_step_config import AppActionWorkflowStepConfig
    from ..models.app_action_workflow_trigger_config import AppActionWorkflowTriggerConfig
    from ..models.refs_ref import RefsRef
    from ..models.sql_null_bool import SqlNullBool


T = TypeVar("T", bound="AppActionWorkflowConfig")


@_attrs_define
class AppActionWorkflowConfig:
    """
    Attributes:
        action_workflow_id (str | Unset):
        app_config_id (str | Unset):
        app_id (str | Unset):
        break_glass_role_arn (str | Unset):
        component_dependency_ids (list[str] | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        enable_kube_config (SqlNullBool | Unset):
        id (str | Unset):
        image (str | Unset): Image is an optional container image the action's steps run inside.
        is_healthcheck (bool | Unset):
        kubernetes_context_name (str | Unset): KubernetesContextName is the name of an AppKubernetesContextConfig on
            the same AppConfig. Empty means fall back to the implicit sandbox
            default. Stored as a name (not an FK) so it remains stable across
            AppConfig versions.
        references (list[str] | Unset):
        refs (list[RefsRef] | Unset):
        role (str | Unset):
        skip_on_failure (bool | Unset): SkipOnFailure lets the parent workflow continue when a lifecycle run of
            this action exhausts its retries. Unset stops the workflow.
        steps (list[AppActionWorkflowStepConfig] | Unset):
        timeout (int | Unset):
        triggers (list[AppActionWorkflowTriggerConfig] | Unset): INFO: if adding new associations here, ensure they are
            added to the batch delete activity
        updated_at (str | Unset):
    """

    action_workflow_id: str | Unset = UNSET
    app_config_id: str | Unset = UNSET
    app_id: str | Unset = UNSET
    break_glass_role_arn: str | Unset = UNSET
    component_dependency_ids: list[str] | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    enable_kube_config: SqlNullBool | Unset = UNSET
    id: str | Unset = UNSET
    image: str | Unset = UNSET
    is_healthcheck: bool | Unset = UNSET
    kubernetes_context_name: str | Unset = UNSET
    references: list[str] | Unset = UNSET
    refs: list[RefsRef] | Unset = UNSET
    role: str | Unset = UNSET
    skip_on_failure: bool | Unset = UNSET
    steps: list[AppActionWorkflowStepConfig] | Unset = UNSET
    timeout: int | Unset = UNSET
    triggers: list[AppActionWorkflowTriggerConfig] | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action_workflow_id = self.action_workflow_id

        app_config_id = self.app_config_id

        app_id = self.app_id

        break_glass_role_arn = self.break_glass_role_arn

        component_dependency_ids: list[str] | Unset = UNSET
        if not isinstance(self.component_dependency_ids, Unset):
            component_dependency_ids = self.component_dependency_ids

        created_at = self.created_at

        created_by_id = self.created_by_id

        enable_kube_config: dict[str, Any] | Unset = UNSET
        if not isinstance(self.enable_kube_config, Unset):
            enable_kube_config = self.enable_kube_config.to_dict()

        id = self.id

        image = self.image

        is_healthcheck = self.is_healthcheck

        kubernetes_context_name = self.kubernetes_context_name

        references: list[str] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = self.references

        refs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.refs, Unset):
            refs = []
            for refs_item_data in self.refs:
                refs_item = refs_item_data.to_dict()
                refs.append(refs_item)

        role = self.role

        skip_on_failure = self.skip_on_failure

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        timeout = self.timeout

        triggers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.triggers, Unset):
            triggers = []
            for triggers_item_data in self.triggers:
                triggers_item = triggers_item_data.to_dict()
                triggers.append(triggers_item)

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action_workflow_id is not UNSET:
            field_dict["action_workflow_id"] = action_workflow_id
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if break_glass_role_arn is not UNSET:
            field_dict["break_glass_role_arn"] = break_glass_role_arn
        if component_dependency_ids is not UNSET:
            field_dict["component_dependency_ids"] = component_dependency_ids
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if enable_kube_config is not UNSET:
            field_dict["enable_kube_config"] = enable_kube_config
        if id is not UNSET:
            field_dict["id"] = id
        if image is not UNSET:
            field_dict["image"] = image
        if is_healthcheck is not UNSET:
            field_dict["is_healthcheck"] = is_healthcheck
        if kubernetes_context_name is not UNSET:
            field_dict["kubernetes_context_name"] = kubernetes_context_name
        if references is not UNSET:
            field_dict["references"] = references
        if refs is not UNSET:
            field_dict["refs"] = refs
        if role is not UNSET:
            field_dict["role"] = role
        if skip_on_failure is not UNSET:
            field_dict["skip_on_failure"] = skip_on_failure
        if steps is not UNSET:
            field_dict["steps"] = steps
        if timeout is not UNSET:
            field_dict["timeout"] = timeout
        if triggers is not UNSET:
            field_dict["triggers"] = triggers
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_action_workflow_step_config import AppActionWorkflowStepConfig  # noqa: PLC0415
        from ..models.app_action_workflow_trigger_config import AppActionWorkflowTriggerConfig  # noqa: PLC0415
        from ..models.refs_ref import RefsRef  # noqa: PLC0415
        from ..models.sql_null_bool import SqlNullBool  # noqa: PLC0415

        d = dict(src_dict)
        action_workflow_id = d.pop("action_workflow_id", UNSET)

        app_config_id = d.pop("app_config_id", UNSET)

        app_id = d.pop("app_id", UNSET)

        break_glass_role_arn = d.pop("break_glass_role_arn", UNSET)

        component_dependency_ids = cast(list[str], d.pop("component_dependency_ids", UNSET))

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        _enable_kube_config = d.pop("enable_kube_config", UNSET)
        enable_kube_config: SqlNullBool | Unset
        if isinstance(_enable_kube_config, Unset):
            enable_kube_config = UNSET
        else:
            enable_kube_config = SqlNullBool.from_dict(_enable_kube_config)

        id = d.pop("id", UNSET)

        image = d.pop("image", UNSET)

        is_healthcheck = d.pop("is_healthcheck", UNSET)

        kubernetes_context_name = d.pop("kubernetes_context_name", UNSET)

        references = cast(list[str], d.pop("references", UNSET))

        _refs = d.pop("refs", UNSET)
        refs: list[RefsRef] | Unset = UNSET
        if _refs is not UNSET:
            refs = []
            for refs_item_data in _refs:
                refs_item = RefsRef.from_dict(refs_item_data)

                refs.append(refs_item)

        role = d.pop("role", UNSET)

        skip_on_failure = d.pop("skip_on_failure", UNSET)

        _steps = d.pop("steps", UNSET)
        steps: list[AppActionWorkflowStepConfig] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = AppActionWorkflowStepConfig.from_dict(steps_item_data)

                steps.append(steps_item)

        timeout = d.pop("timeout", UNSET)

        _triggers = d.pop("triggers", UNSET)
        triggers: list[AppActionWorkflowTriggerConfig] | Unset = UNSET
        if _triggers is not UNSET:
            triggers = []
            for triggers_item_data in _triggers:
                triggers_item = AppActionWorkflowTriggerConfig.from_dict(triggers_item_data)

                triggers.append(triggers_item)

        updated_at = d.pop("updated_at", UNSET)

        app_action_workflow_config = cls(
            action_workflow_id=action_workflow_id,
            app_config_id=app_config_id,
            app_id=app_id,
            break_glass_role_arn=break_glass_role_arn,
            component_dependency_ids=component_dependency_ids,
            created_at=created_at,
            created_by_id=created_by_id,
            enable_kube_config=enable_kube_config,
            id=id,
            image=image,
            is_healthcheck=is_healthcheck,
            kubernetes_context_name=kubernetes_context_name,
            references=references,
            refs=refs,
            role=role,
            skip_on_failure=skip_on_failure,
            steps=steps,
            timeout=timeout,
            triggers=triggers,
            updated_at=updated_at,
        )

        app_action_workflow_config.additional_properties = d
        return app_action_workflow_config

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
