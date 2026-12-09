from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_install_approval_option import AppInstallApprovalOption
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_install_config_component_toggles import AppInstallConfigComponentToggles
    from ..models.config_custom_nested_stack import ConfigCustomNestedStack
    from ..models.config_uploaded_ui_definition import ConfigUploadedUIDefinition
    from ..models.github_com_nuonco_nuon_pkg_labels_labels import GithubComNuoncoNuonPkgLabelsLabels


T = TypeVar("T", bound="AppInstallConfig")


@_attrs_define
class AppInstallConfig:
    """
    Attributes:
        action_timeout (int | None | Unset):
        approval_option (AppInstallApprovalOption | Unset):
        component_toggles (AppInstallConfigComponentToggles | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        custom_nested_stacks (list[ConfigCustomNestedStack] | Unset):
        id (str | Unset):
        install_id (str | Unset):
        labels (GithubComNuoncoNuonPkgLabelsLabels | Unset):
        org_id (str | Unset):
        registry_retention_mode (None | str | Unset):
        runner_image_auto_update (bool | None | Unset):
        runner_image_id (str | Unset):
        runner_nested_template_url (str | Unset):
        telemetry_enabled (bool | None | Unset):
        ui_definition (ConfigUploadedUIDefinition | Unset):
        updated_at (str | Unset):
        vpc_nested_template_url (str | Unset): Per-install stack template overrides (nil = use app config default)
    """

    action_timeout: int | None | Unset = UNSET
    approval_option: AppInstallApprovalOption | Unset = UNSET
    component_toggles: AppInstallConfigComponentToggles | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    custom_nested_stacks: list[ConfigCustomNestedStack] | Unset = UNSET
    id: str | Unset = UNSET
    install_id: str | Unset = UNSET
    labels: GithubComNuoncoNuonPkgLabelsLabels | Unset = UNSET
    org_id: str | Unset = UNSET
    registry_retention_mode: None | str | Unset = UNSET
    runner_image_auto_update: bool | None | Unset = UNSET
    runner_image_id: str | Unset = UNSET
    runner_nested_template_url: str | Unset = UNSET
    telemetry_enabled: bool | None | Unset = UNSET
    ui_definition: ConfigUploadedUIDefinition | Unset = UNSET
    updated_at: str | Unset = UNSET
    vpc_nested_template_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action_timeout: int | None | Unset
        if isinstance(self.action_timeout, Unset):
            action_timeout = UNSET
        else:
            action_timeout = self.action_timeout

        approval_option: str | Unset = UNSET
        if not isinstance(self.approval_option, Unset):
            approval_option = self.approval_option.value

        component_toggles: dict[str, Any] | Unset = UNSET
        if not isinstance(self.component_toggles, Unset):
            component_toggles = self.component_toggles.to_dict()

        created_at = self.created_at

        created_by_id = self.created_by_id

        custom_nested_stacks: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.custom_nested_stacks, Unset):
            custom_nested_stacks = []
            for custom_nested_stacks_item_data in self.custom_nested_stacks:
                custom_nested_stacks_item = custom_nested_stacks_item_data.to_dict()
                custom_nested_stacks.append(custom_nested_stacks_item)

        id = self.id

        install_id = self.install_id

        labels: dict[str, Any] | Unset = UNSET
        if not isinstance(self.labels, Unset):
            labels = self.labels.to_dict()

        org_id = self.org_id

        registry_retention_mode: None | str | Unset
        if isinstance(self.registry_retention_mode, Unset):
            registry_retention_mode = UNSET
        else:
            registry_retention_mode = self.registry_retention_mode

        runner_image_auto_update: bool | None | Unset
        if isinstance(self.runner_image_auto_update, Unset):
            runner_image_auto_update = UNSET
        else:
            runner_image_auto_update = self.runner_image_auto_update

        runner_image_id = self.runner_image_id

        runner_nested_template_url = self.runner_nested_template_url

        telemetry_enabled: bool | None | Unset
        if isinstance(self.telemetry_enabled, Unset):
            telemetry_enabled = UNSET
        else:
            telemetry_enabled = self.telemetry_enabled

        ui_definition: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ui_definition, Unset):
            ui_definition = self.ui_definition.to_dict()

        updated_at = self.updated_at

        vpc_nested_template_url = self.vpc_nested_template_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action_timeout is not UNSET:
            field_dict["action_timeout"] = action_timeout
        if approval_option is not UNSET:
            field_dict["approval_option"] = approval_option
        if component_toggles is not UNSET:
            field_dict["component_toggles"] = component_toggles
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if custom_nested_stacks is not UNSET:
            field_dict["custom_nested_stacks"] = custom_nested_stacks
        if id is not UNSET:
            field_dict["id"] = id
        if install_id is not UNSET:
            field_dict["install_id"] = install_id
        if labels is not UNSET:
            field_dict["labels"] = labels
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if registry_retention_mode is not UNSET:
            field_dict["registry_retention_mode"] = registry_retention_mode
        if runner_image_auto_update is not UNSET:
            field_dict["runner_image_auto_update"] = runner_image_auto_update
        if runner_image_id is not UNSET:
            field_dict["runner_image_id"] = runner_image_id
        if runner_nested_template_url is not UNSET:
            field_dict["runner_nested_template_url"] = runner_nested_template_url
        if telemetry_enabled is not UNSET:
            field_dict["telemetry_enabled"] = telemetry_enabled
        if ui_definition is not UNSET:
            field_dict["ui_definition"] = ui_definition
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if vpc_nested_template_url is not UNSET:
            field_dict["vpc_nested_template_url"] = vpc_nested_template_url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_install_config_component_toggles import AppInstallConfigComponentToggles  # noqa: PLC0415
        from ..models.config_custom_nested_stack import ConfigCustomNestedStack  # noqa: PLC0415
        from ..models.config_uploaded_ui_definition import ConfigUploadedUIDefinition  # noqa: PLC0415
        from ..models.github_com_nuonco_nuon_pkg_labels_labels import GithubComNuoncoNuonPkgLabelsLabels  # noqa: PLC0415

        d = dict(src_dict)

        def _parse_action_timeout(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        action_timeout = _parse_action_timeout(d.pop("action_timeout", UNSET))

        _approval_option = d.pop("approval_option", UNSET)
        approval_option: AppInstallApprovalOption | Unset
        if isinstance(_approval_option, Unset):
            approval_option = UNSET
        else:
            approval_option = AppInstallApprovalOption(_approval_option)

        _component_toggles = d.pop("component_toggles", UNSET)
        component_toggles: AppInstallConfigComponentToggles | Unset
        if isinstance(_component_toggles, Unset):
            component_toggles = UNSET
        else:
            component_toggles = AppInstallConfigComponentToggles.from_dict(_component_toggles)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        _custom_nested_stacks = d.pop("custom_nested_stacks", UNSET)
        custom_nested_stacks: list[ConfigCustomNestedStack] | Unset = UNSET
        if _custom_nested_stacks is not UNSET:
            custom_nested_stacks = []
            for custom_nested_stacks_item_data in _custom_nested_stacks:
                custom_nested_stacks_item = ConfigCustomNestedStack.from_dict(custom_nested_stacks_item_data)

                custom_nested_stacks.append(custom_nested_stacks_item)

        id = d.pop("id", UNSET)

        install_id = d.pop("install_id", UNSET)

        _labels = d.pop("labels", UNSET)
        labels: GithubComNuoncoNuonPkgLabelsLabels | Unset
        if isinstance(_labels, Unset):
            labels = UNSET
        else:
            labels = GithubComNuoncoNuonPkgLabelsLabels.from_dict(_labels)

        org_id = d.pop("org_id", UNSET)

        def _parse_registry_retention_mode(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        registry_retention_mode = _parse_registry_retention_mode(d.pop("registry_retention_mode", UNSET))

        def _parse_runner_image_auto_update(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        runner_image_auto_update = _parse_runner_image_auto_update(d.pop("runner_image_auto_update", UNSET))

        runner_image_id = d.pop("runner_image_id", UNSET)

        runner_nested_template_url = d.pop("runner_nested_template_url", UNSET)

        def _parse_telemetry_enabled(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        telemetry_enabled = _parse_telemetry_enabled(d.pop("telemetry_enabled", UNSET))

        _ui_definition = d.pop("ui_definition", UNSET)
        ui_definition: ConfigUploadedUIDefinition | Unset
        if isinstance(_ui_definition, Unset):
            ui_definition = UNSET
        else:
            ui_definition = ConfigUploadedUIDefinition.from_dict(_ui_definition)

        updated_at = d.pop("updated_at", UNSET)

        vpc_nested_template_url = d.pop("vpc_nested_template_url", UNSET)

        app_install_config = cls(
            action_timeout=action_timeout,
            approval_option=approval_option,
            component_toggles=component_toggles,
            created_at=created_at,
            created_by_id=created_by_id,
            custom_nested_stacks=custom_nested_stacks,
            id=id,
            install_id=install_id,
            labels=labels,
            org_id=org_id,
            registry_retention_mode=registry_retention_mode,
            runner_image_auto_update=runner_image_auto_update,
            runner_image_id=runner_image_id,
            runner_nested_template_url=runner_nested_template_url,
            telemetry_enabled=telemetry_enabled,
            ui_definition=ui_definition,
            updated_at=updated_at,
            vpc_nested_template_url=vpc_nested_template_url,
        )

        app_install_config.additional_properties = d
        return app_install_config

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
