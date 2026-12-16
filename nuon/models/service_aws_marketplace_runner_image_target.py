from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_app_aws_marketplace_runner_image import AppAppAWSMarketplaceRunnerImage


T = TypeVar("T", bound="ServiceAWSMarketplaceRunnerImageTarget")


@_attrs_define
class ServiceAWSMarketplaceRunnerImageTarget:
    """
    Attributes:
        container_product_id (str | Unset):
        latest (AppAppAWSMarketplaceRunnerImage | Unset):
        repository (str | Unset):
        repository_prefix (str | Unset):
        source_repository (str | Unset):
        source_tag (str | Unset):
    """

    container_product_id: str | Unset = UNSET
    latest: AppAppAWSMarketplaceRunnerImage | Unset = UNSET
    repository: str | Unset = UNSET
    repository_prefix: str | Unset = UNSET
    source_repository: str | Unset = UNSET
    source_tag: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        container_product_id = self.container_product_id

        latest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.latest, Unset):
            latest = self.latest.to_dict()

        repository = self.repository

        repository_prefix = self.repository_prefix

        source_repository = self.source_repository

        source_tag = self.source_tag

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if container_product_id is not UNSET:
            field_dict["container_product_id"] = container_product_id
        if latest is not UNSET:
            field_dict["latest"] = latest
        if repository is not UNSET:
            field_dict["repository"] = repository
        if repository_prefix is not UNSET:
            field_dict["repository_prefix"] = repository_prefix
        if source_repository is not UNSET:
            field_dict["source_repository"] = source_repository
        if source_tag is not UNSET:
            field_dict["source_tag"] = source_tag

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_app_aws_marketplace_runner_image import AppAppAWSMarketplaceRunnerImage  # noqa: PLC0415

        d = dict(src_dict)
        container_product_id = d.pop("container_product_id", UNSET)

        _latest = d.pop("latest", UNSET)
        latest: AppAppAWSMarketplaceRunnerImage | Unset
        if isinstance(_latest, Unset):
            latest = UNSET
        else:
            latest = AppAppAWSMarketplaceRunnerImage.from_dict(_latest)

        repository = d.pop("repository", UNSET)

        repository_prefix = d.pop("repository_prefix", UNSET)

        source_repository = d.pop("source_repository", UNSET)

        source_tag = d.pop("source_tag", UNSET)

        service_aws_marketplace_runner_image_target = cls(
            container_product_id=container_product_id,
            latest=latest,
            repository=repository,
            repository_prefix=repository_prefix,
            source_repository=source_repository,
            source_tag=source_tag,
        )

        service_aws_marketplace_runner_image_target.additional_properties = d
        return service_aws_marketplace_runner_image_target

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
