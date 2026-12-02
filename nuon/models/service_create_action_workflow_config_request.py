from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_create_action_workflow_config_step_request import ServiceCreateActionWorkflowConfigStepRequest
    from ..models.service_create_action_workflow_config_trigger_request import (
        ServiceCreateActionWorkflowConfigTriggerRequest,
    )


T = TypeVar("T", bound="ServiceCreateActionWorkflowConfigRequest")


@_attrs_define
class ServiceCreateActionWorkflowConfigRequest:
    """
    Attributes:
        app_config_id (str):
        steps (list[ServiceCreateActionWorkflowConfigStepRequest]):
        triggers (list[ServiceCreateActionWorkflowConfigTriggerRequest]):
        break_glass_role_arn (str | Unset):
        dependencies (list[str] | Unset):
        enable_kube_config (bool | None | Unset):
        image (str | Unset):
        is_healthcheck (bool | Unset):
        kubernetes_context (str | Unset):
        references (list[str] | Unset):
        role (str | Unset):
        skip_on_failure (bool | Unset):
        timeout (int | Unset):
    """

    app_config_id: str
    steps: list[ServiceCreateActionWorkflowConfigStepRequest]
    triggers: list[ServiceCreateActionWorkflowConfigTriggerRequest]
    break_glass_role_arn: str | Unset = UNSET
    dependencies: list[str] | Unset = UNSET
    enable_kube_config: bool | None | Unset = UNSET
    image: str | Unset = UNSET
    is_healthcheck: bool | Unset = UNSET
    kubernetes_context: str | Unset = UNSET
    references: list[str] | Unset = UNSET
    role: str | Unset = UNSET
    skip_on_failure: bool | Unset = UNSET
    timeout: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_config_id = self.app_config_id

        steps = []
        for steps_item_data in self.steps:
            steps_item = steps_item_data.to_dict()
            steps.append(steps_item)

        triggers = []
        for triggers_item_data in self.triggers:
            triggers_item = triggers_item_data.to_dict()
            triggers.append(triggers_item)

        break_glass_role_arn = self.break_glass_role_arn

        dependencies: list[str] | Unset = UNSET
        if not isinstance(self.dependencies, Unset):
            dependencies = self.dependencies

        enable_kube_config: bool | None | Unset
        if isinstance(self.enable_kube_config, Unset):
            enable_kube_config = UNSET
        else:
            enable_kube_config = self.enable_kube_config

        image = self.image

        is_healthcheck = self.is_healthcheck

        kubernetes_context = self.kubernetes_context

        references: list[str] | Unset = UNSET
        if not isinstance(self.references, Unset):
            references = self.references

        role = self.role

        skip_on_failure = self.skip_on_failure

        timeout = self.timeout

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "app_config_id": app_config_id,
                "steps": steps,
                "triggers": triggers,
            }
        )
        if break_glass_role_arn is not UNSET:
            field_dict["break_glass_role_arn"] = break_glass_role_arn
        if dependencies is not UNSET:
            field_dict["dependencies"] = dependencies
        if enable_kube_config is not UNSET:
            field_dict["enable_kube_config"] = enable_kube_config
        if image is not UNSET:
            field_dict["image"] = image
        if is_healthcheck is not UNSET:
            field_dict["is_healthcheck"] = is_healthcheck
        if kubernetes_context is not UNSET:
            field_dict["kubernetes_context"] = kubernetes_context
        if references is not UNSET:
            field_dict["references"] = references
        if role is not UNSET:
            field_dict["role"] = role
        if skip_on_failure is not UNSET:
            field_dict["skip_on_failure"] = skip_on_failure
        if timeout is not UNSET:
            field_dict["timeout"] = timeout

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_create_action_workflow_config_step_request import (
            ServiceCreateActionWorkflowConfigStepRequest,  # noqa: PLC0415
        )
        from ..models.service_create_action_workflow_config_trigger_request import (
            ServiceCreateActionWorkflowConfigTriggerRequest,  # noqa: PLC0415
        )

        d = dict(src_dict)
        app_config_id = d.pop("app_config_id")

        steps = []
        _steps = d.pop("steps")
        for steps_item_data in _steps:
            steps_item = ServiceCreateActionWorkflowConfigStepRequest.from_dict(steps_item_data)

            steps.append(steps_item)

        triggers = []
        _triggers = d.pop("triggers")
        for triggers_item_data in _triggers:
            triggers_item = ServiceCreateActionWorkflowConfigTriggerRequest.from_dict(triggers_item_data)

            triggers.append(triggers_item)

        break_glass_role_arn = d.pop("break_glass_role_arn", UNSET)

        dependencies = cast(list[str], d.pop("dependencies", UNSET))

        def _parse_enable_kube_config(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        enable_kube_config = _parse_enable_kube_config(d.pop("enable_kube_config", UNSET))

        image = d.pop("image", UNSET)

        is_healthcheck = d.pop("is_healthcheck", UNSET)

        kubernetes_context = d.pop("kubernetes_context", UNSET)

        references = cast(list[str], d.pop("references", UNSET))

        role = d.pop("role", UNSET)

        skip_on_failure = d.pop("skip_on_failure", UNSET)

        timeout = d.pop("timeout", UNSET)

        service_create_action_workflow_config_request = cls(
            app_config_id=app_config_id,
            steps=steps,
            triggers=triggers,
            break_glass_role_arn=break_glass_role_arn,
            dependencies=dependencies,
            enable_kube_config=enable_kube_config,
            image=image,
            is_healthcheck=is_healthcheck,
            kubernetes_context=kubernetes_context,
            references=references,
            role=role,
            skip_on_failure=skip_on_failure,
            timeout=timeout,
        )

        service_create_action_workflow_config_request.additional_properties = d
        return service_create_action_workflow_config_request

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
