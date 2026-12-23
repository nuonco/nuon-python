from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.service_aws_marketplace_artifact_copy_action import ServiceAWSMarketplaceArtifactCopyAction
from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceAWSMarketplaceArtifactCopy")


@_attrs_define
class ServiceAWSMarketplaceArtifactCopy:
    """
    Attributes:
        action (ServiceAWSMarketplaceArtifactCopyAction | Unset):
        build_id (str | Unset):
        destination (str | Unset):
        digest (str | Unset):
        source (str | Unset):
    """

    action: ServiceAWSMarketplaceArtifactCopyAction | Unset = UNSET
    build_id: str | Unset = UNSET
    destination: str | Unset = UNSET
    digest: str | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action.value

        build_id = self.build_id

        destination = self.destination

        digest = self.digest

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if build_id is not UNSET:
            field_dict["build_id"] = build_id
        if destination is not UNSET:
            field_dict["destination"] = destination
        if digest is not UNSET:
            field_dict["digest"] = digest
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: ServiceAWSMarketplaceArtifactCopyAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = ServiceAWSMarketplaceArtifactCopyAction(_action)

        build_id = d.pop("build_id", UNSET)

        destination = d.pop("destination", UNSET)

        digest = d.pop("digest", UNSET)

        source = d.pop("source", UNSET)

        service_aws_marketplace_artifact_copy = cls(
            action=action,
            build_id=build_id,
            destination=destination,
            digest=digest,
            source=source,
        )

        service_aws_marketplace_artifact_copy.additional_properties = d
        return service_aws_marketplace_artifact_copy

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
