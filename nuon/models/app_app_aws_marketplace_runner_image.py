from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="AppAppAWSMarketplaceRunnerImage")


@_attrs_define
class AppAppAWSMarketplaceRunnerImage:
    """
    Attributes:
        app_id (str | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        digest (str | Unset):
        id (str | Unset):
        org_id (str | Unset):
        repository (str | Unset):
        source_digest (str | Unset):
        source_image (str | Unset):
        tag (str | Unset):
        updated_at (str | Unset):
    """

    app_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    digest: str | Unset = UNSET
    id: str | Unset = UNSET
    org_id: str | Unset = UNSET
    repository: str | Unset = UNSET
    source_digest: str | Unset = UNSET
    source_image: str | Unset = UNSET
    tag: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_id = self.app_id

        created_at = self.created_at

        created_by_id = self.created_by_id

        digest = self.digest

        id = self.id

        org_id = self.org_id

        repository = self.repository

        source_digest = self.source_digest

        source_image = self.source_image

        tag = self.tag

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_id is not UNSET:
            field_dict["app_id"] = app_id
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if digest is not UNSET:
            field_dict["digest"] = digest
        if id is not UNSET:
            field_dict["id"] = id
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if repository is not UNSET:
            field_dict["repository"] = repository
        if source_digest is not UNSET:
            field_dict["source_digest"] = source_digest
        if source_image is not UNSET:
            field_dict["source_image"] = source_image
        if tag is not UNSET:
            field_dict["tag"] = tag
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        app_id = d.pop("app_id", UNSET)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        digest = d.pop("digest", UNSET)

        id = d.pop("id", UNSET)

        org_id = d.pop("org_id", UNSET)

        repository = d.pop("repository", UNSET)

        source_digest = d.pop("source_digest", UNSET)

        source_image = d.pop("source_image", UNSET)

        tag = d.pop("tag", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        app_app_aws_marketplace_runner_image = cls(
            app_id=app_id,
            created_at=created_at,
            created_by_id=created_by_id,
            digest=digest,
            id=id,
            org_id=org_id,
            repository=repository,
            source_digest=source_digest,
            source_image=source_image,
            tag=tag,
            updated_at=updated_at,
        )

        app_app_aws_marketplace_runner_image.additional_properties = d
        return app_app_aws_marketplace_runner_image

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
