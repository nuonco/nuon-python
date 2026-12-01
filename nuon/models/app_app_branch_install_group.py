from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.app_install_approval_option import AppInstallApprovalOption
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.github_com_nuonco_nuon_pkg_labels_selector import GithubComNuoncoNuonPkgLabelsSelector


T = TypeVar("T", bound="AppAppBranchInstallGroup")


@_attrs_define
class AppAppBranchInstallGroup:
    """
    Attributes:
        app_branch_config_id (str | Unset):
        approval_option (AppInstallApprovalOption | Unset):
        auto_approve_on_policies_passing (bool | None | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        default (bool | Unset):
        id (str | Unset):
        install_approval_option (AppInstallApprovalOption | Unset):
        label_selector (GithubComNuoncoNuonPkgLabelsSelector | Unset):
        max_parallel (int | Unset):
        name (str | Unset):
        order (int | Unset):
        org_id (str | Unset):
        updated_at (str | Unset):
    """

    app_branch_config_id: str | Unset = UNSET
    approval_option: AppInstallApprovalOption | Unset = UNSET
    auto_approve_on_policies_passing: bool | None | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    default: bool | Unset = UNSET
    id: str | Unset = UNSET
    install_approval_option: AppInstallApprovalOption | Unset = UNSET
    label_selector: GithubComNuoncoNuonPkgLabelsSelector | Unset = UNSET
    max_parallel: int | Unset = UNSET
    name: str | Unset = UNSET
    order: int | Unset = UNSET
    org_id: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_branch_config_id = self.app_branch_config_id

        approval_option: str | Unset = UNSET
        if not isinstance(self.approval_option, Unset):
            approval_option = self.approval_option.value

        auto_approve_on_policies_passing: bool | None | Unset
        if isinstance(self.auto_approve_on_policies_passing, Unset):
            auto_approve_on_policies_passing = UNSET
        else:
            auto_approve_on_policies_passing = self.auto_approve_on_policies_passing

        created_at = self.created_at

        created_by_id = self.created_by_id

        default = self.default

        id = self.id

        install_approval_option: str | Unset = UNSET
        if not isinstance(self.install_approval_option, Unset):
            install_approval_option = self.install_approval_option.value

        label_selector: dict[str, Any] | Unset = UNSET
        if not isinstance(self.label_selector, Unset):
            label_selector = self.label_selector.to_dict()

        max_parallel = self.max_parallel

        name = self.name

        order = self.order

        org_id = self.org_id

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_branch_config_id is not UNSET:
            field_dict["app_branch_config_id"] = app_branch_config_id
        if approval_option is not UNSET:
            field_dict["approval_option"] = approval_option
        if auto_approve_on_policies_passing is not UNSET:
            field_dict["auto_approve_on_policies_passing"] = auto_approve_on_policies_passing
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if default is not UNSET:
            field_dict["default"] = default
        if id is not UNSET:
            field_dict["id"] = id
        if install_approval_option is not UNSET:
            field_dict["install_approval_option"] = install_approval_option
        if label_selector is not UNSET:
            field_dict["label_selector"] = label_selector
        if max_parallel is not UNSET:
            field_dict["max_parallel"] = max_parallel
        if name is not UNSET:
            field_dict["name"] = name
        if order is not UNSET:
            field_dict["order"] = order
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.github_com_nuonco_nuon_pkg_labels_selector import GithubComNuoncoNuonPkgLabelsSelector  # noqa: PLC0415

        d = dict(src_dict)
        app_branch_config_id = d.pop("app_branch_config_id", UNSET)

        _approval_option = d.pop("approval_option", UNSET)
        approval_option: AppInstallApprovalOption | Unset
        if isinstance(_approval_option, Unset):
            approval_option = UNSET
        else:
            approval_option = AppInstallApprovalOption(_approval_option)

        def _parse_auto_approve_on_policies_passing(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        auto_approve_on_policies_passing = _parse_auto_approve_on_policies_passing(
            d.pop("auto_approve_on_policies_passing", UNSET)
        )

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        default = d.pop("default", UNSET)

        id = d.pop("id", UNSET)

        _install_approval_option = d.pop("install_approval_option", UNSET)
        install_approval_option: AppInstallApprovalOption | Unset
        if isinstance(_install_approval_option, Unset):
            install_approval_option = UNSET
        else:
            install_approval_option = AppInstallApprovalOption(_install_approval_option)

        _label_selector = d.pop("label_selector", UNSET)
        label_selector: GithubComNuoncoNuonPkgLabelsSelector | Unset
        if isinstance(_label_selector, Unset):
            label_selector = UNSET
        else:
            label_selector = GithubComNuoncoNuonPkgLabelsSelector.from_dict(_label_selector)

        max_parallel = d.pop("max_parallel", UNSET)

        name = d.pop("name", UNSET)

        order = d.pop("order", UNSET)

        org_id = d.pop("org_id", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        app_app_branch_install_group = cls(
            app_branch_config_id=app_branch_config_id,
            approval_option=approval_option,
            auto_approve_on_policies_passing=auto_approve_on_policies_passing,
            created_at=created_at,
            created_by_id=created_by_id,
            default=default,
            id=id,
            install_approval_option=install_approval_option,
            label_selector=label_selector,
            max_parallel=max_parallel,
            name=name,
            order=order,
            org_id=org_id,
            updated_at=updated_at,
        )

        app_app_branch_install_group.additional_properties = d
        return app_app_branch_install_group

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
