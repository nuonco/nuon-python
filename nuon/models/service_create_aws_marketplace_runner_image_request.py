from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceCreateAWSMarketplaceRunnerImageRequest")


@_attrs_define
class ServiceCreateAWSMarketplaceRunnerImageRequest:
    """
    Attributes:
        digest (str | Unset):
        repository (str | Unset):
        source_digest (str | Unset):
        source_image (str | Unset):
        tag (str | Unset):
    """

    digest: str | Unset = UNSET
    repository: str | Unset = UNSET
    source_digest: str | Unset = UNSET
    source_image: str | Unset = UNSET
    tag: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        digest = self.digest

        repository = self.repository

        source_digest = self.source_digest

        source_image = self.source_image

        tag = self.tag

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if digest is not UNSET:
            field_dict["digest"] = digest
        if repository is not UNSET:
            field_dict["repository"] = repository
        if source_digest is not UNSET:
            field_dict["source_digest"] = source_digest
        if source_image is not UNSET:
            field_dict["source_image"] = source_image
        if tag is not UNSET:
            field_dict["tag"] = tag

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        digest = d.pop("digest", UNSET)

        repository = d.pop("repository", UNSET)

        source_digest = d.pop("source_digest", UNSET)

        source_image = d.pop("source_image", UNSET)

        tag = d.pop("tag", UNSET)

        service_create_aws_marketplace_runner_image_request = cls(
            digest=digest,
            repository=repository,
            source_digest=source_digest,
            source_image=source_image,
            tag=tag,
        )

        service_create_aws_marketplace_runner_image_request.additional_properties = d
        return service_create_aws_marketplace_runner_image_request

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
