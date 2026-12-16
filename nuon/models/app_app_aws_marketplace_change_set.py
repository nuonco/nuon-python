from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_aws_marketplace_finding import AppAWSMarketplaceFinding


T = TypeVar("T", bound="AppAppAWSMarketplaceChangeSet")


@_attrs_define
class AppAppAWSMarketplaceChangeSet:
    """
    Attributes:
        app_config_id (str | Unset):
        app_id (str | Unset):
        change_set_id (str | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        entity_id (str | Unset):
        failure_code (str | Unset):
        failure_description (str | Unset):
        findings (list[AppAWSMarketplaceFinding] | Unset):
        finished_at (str | Unset):
        fulfillment_url (str | Unset):
        id (str | Unset):
        kind (str | Unset):
        launch_url (str | Unset):
        name (str | Unset):
        org_id (str | Unset):
        package_hash (str | Unset):
        refreshed_at (str | Unset):
        report_url (str | Unset):
        status (str | Unset):
        template_url (str | Unset):
        updated_at (str | Unset):
        version (str | Unset):
    """

    app_config_id: str | Unset = UNSET
    app_id: str | Unset = UNSET
    change_set_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    entity_id: str | Unset = UNSET
    failure_code: str | Unset = UNSET
    failure_description: str | Unset = UNSET
    findings: list[AppAWSMarketplaceFinding] | Unset = UNSET
    finished_at: str | Unset = UNSET
    fulfillment_url: str | Unset = UNSET
    id: str | Unset = UNSET
    kind: str | Unset = UNSET
    launch_url: str | Unset = UNSET
    name: str | Unset = UNSET
    org_id: str | Unset = UNSET
    package_hash: str | Unset = UNSET
    refreshed_at: str | Unset = UNSET
    report_url: str | Unset = UNSET
    status: str | Unset = UNSET
    template_url: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_config_id = self.app_config_id

        app_id = self.app_id

        change_set_id = self.change_set_id

        created_at = self.created_at

        created_by_id = self.created_by_id

        entity_id = self.entity_id

        failure_code = self.failure_code

        failure_description = self.failure_description

        findings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.findings, Unset):
            findings = []
            for findings_item_data in self.findings:
                findings_item = findings_item_data.to_dict()
                findings.append(findings_item)

        finished_at = self.finished_at

        fulfillment_url = self.fulfillment_url

        id = self.id

        kind = self.kind

        launch_url = self.launch_url

        name = self.name

        org_id = self.org_id

        package_hash = self.package_hash

        refreshed_at = self.refreshed_at

        report_url = self.report_url

        status = self.status

        template_url = self.template_url

        updated_at = self.updated_at

        version = self.version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if change_set_id is not UNSET:
            field_dict["change_set_id"] = change_set_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if entity_id is not UNSET:
            field_dict["entity_id"] = entity_id
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code
        if failure_description is not UNSET:
            field_dict["failure_description"] = failure_description
        if findings is not UNSET:
            field_dict["findings"] = findings
        if finished_at is not UNSET:
            field_dict["finished_at"] = finished_at
        if fulfillment_url is not UNSET:
            field_dict["fulfillment_url"] = fulfillment_url
        if id is not UNSET:
            field_dict["id"] = id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if launch_url is not UNSET:
            field_dict["launch_url"] = launch_url
        if name is not UNSET:
            field_dict["name"] = name
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if package_hash is not UNSET:
            field_dict["package_hash"] = package_hash
        if refreshed_at is not UNSET:
            field_dict["refreshed_at"] = refreshed_at
        if report_url is not UNSET:
            field_dict["report_url"] = report_url
        if status is not UNSET:
            field_dict["status"] = status
        if template_url is not UNSET:
            field_dict["template_url"] = template_url
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at
        if version is not UNSET:
            field_dict["version"] = version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_aws_marketplace_finding import AppAWSMarketplaceFinding  # noqa: PLC0415

        d = dict(src_dict)
        app_config_id = d.pop("app_config_id", UNSET)

        app_id = d.pop("app_id", UNSET)

        change_set_id = d.pop("change_set_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        entity_id = d.pop("entity_id", UNSET)

        failure_code = d.pop("failure_code", UNSET)

        failure_description = d.pop("failure_description", UNSET)

        _findings = d.pop("findings", UNSET)
        findings: list[AppAWSMarketplaceFinding] | Unset = UNSET
        if _findings is not UNSET:
            findings = []
            for findings_item_data in _findings:
                findings_item = AppAWSMarketplaceFinding.from_dict(findings_item_data)

                findings.append(findings_item)

        finished_at = d.pop("finished_at", UNSET)

        fulfillment_url = d.pop("fulfillment_url", UNSET)

        id = d.pop("id", UNSET)

        kind = d.pop("kind", UNSET)

        launch_url = d.pop("launch_url", UNSET)

        name = d.pop("name", UNSET)

        org_id = d.pop("org_id", UNSET)

        package_hash = d.pop("package_hash", UNSET)

        refreshed_at = d.pop("refreshed_at", UNSET)

        report_url = d.pop("report_url", UNSET)

        status = d.pop("status", UNSET)

        template_url = d.pop("template_url", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        version = d.pop("version", UNSET)

        app_app_aws_marketplace_change_set = cls(
            app_config_id=app_config_id,
            app_id=app_id,
            change_set_id=change_set_id,
            created_at=created_at,
            created_by_id=created_by_id,
            entity_id=entity_id,
            failure_code=failure_code,
            failure_description=failure_description,
            findings=findings,
            finished_at=finished_at,
            fulfillment_url=fulfillment_url,
            id=id,
            kind=kind,
            launch_url=launch_url,
            name=name,
            org_id=org_id,
            package_hash=package_hash,
            refreshed_at=refreshed_at,
            report_url=report_url,
            status=status,
            template_url=template_url,
            updated_at=updated_at,
            version=version,
        )

        app_app_aws_marketplace_change_set.additional_properties = d
        return app_app_aws_marketplace_change_set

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
