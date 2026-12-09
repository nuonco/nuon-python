from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configs_oci_registry_repository import ConfigsOCIRegistryRepository
    from ..models.kube_cluster_info import KubeClusterInfo
    from ..models.plantypes_sandbox_mode import PlantypesSandboxMode


T = TypeVar("T", bound="PlantypesPruneOCIPlan")


@_attrs_define
class PlantypesPruneOCIPlan:
    """
    Attributes:
        cluster_info (KubeClusterInfo):
        registry (ConfigsOCIRegistryRepository):
        dry_run (bool | Unset):
        grace_period_seconds (int | Unset):
        keep_tags (list[str] | Unset):
        max_deletes (int | Unset):
        owned_tags (list[str] | Unset):
        sandbox_mode (PlantypesSandboxMode | Unset):
    """

    cluster_info: KubeClusterInfo
    registry: ConfigsOCIRegistryRepository
    dry_run: bool | Unset = UNSET
    grace_period_seconds: int | Unset = UNSET
    keep_tags: list[str] | Unset = UNSET
    max_deletes: int | Unset = UNSET
    owned_tags: list[str] | Unset = UNSET
    sandbox_mode: PlantypesSandboxMode | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cluster_info = self.cluster_info.to_dict()

        registry = self.registry.to_dict()

        dry_run = self.dry_run

        grace_period_seconds = self.grace_period_seconds

        keep_tags: list[str] | Unset = UNSET
        if not isinstance(self.keep_tags, Unset):
            keep_tags = self.keep_tags

        max_deletes = self.max_deletes

        owned_tags: list[str] | Unset = UNSET
        if not isinstance(self.owned_tags, Unset):
            owned_tags = self.owned_tags

        sandbox_mode: dict[str, Any] | Unset = UNSET
        if not isinstance(self.sandbox_mode, Unset):
            sandbox_mode = self.sandbox_mode.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "cluster_info": cluster_info,
                "registry": registry,
            }
        )
        if dry_run is not UNSET:
            field_dict["dry_run"] = dry_run
        if grace_period_seconds is not UNSET:
            field_dict["grace_period_seconds"] = grace_period_seconds
        if keep_tags is not UNSET:
            field_dict["keep_tags"] = keep_tags
        if max_deletes is not UNSET:
            field_dict["max_deletes"] = max_deletes
        if owned_tags is not UNSET:
            field_dict["owned_tags"] = owned_tags
        if sandbox_mode is not UNSET:
            field_dict["sandbox_mode"] = sandbox_mode

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configs_oci_registry_repository import ConfigsOCIRegistryRepository  # noqa: PLC0415
        from ..models.kube_cluster_info import KubeClusterInfo  # noqa: PLC0415
        from ..models.plantypes_sandbox_mode import PlantypesSandboxMode  # noqa: PLC0415

        d = dict(src_dict)
        cluster_info = KubeClusterInfo.from_dict(d.pop("cluster_info"))

        registry = ConfigsOCIRegistryRepository.from_dict(d.pop("registry"))

        dry_run = d.pop("dry_run", UNSET)

        grace_period_seconds = d.pop("grace_period_seconds", UNSET)

        keep_tags = cast(list[str], d.pop("keep_tags", UNSET))

        max_deletes = d.pop("max_deletes", UNSET)

        owned_tags = cast(list[str], d.pop("owned_tags", UNSET))

        _sandbox_mode = d.pop("sandbox_mode", UNSET)
        sandbox_mode: PlantypesSandboxMode | Unset
        if isinstance(_sandbox_mode, Unset):
            sandbox_mode = UNSET
        else:
            sandbox_mode = PlantypesSandboxMode.from_dict(_sandbox_mode)

        plantypes_prune_oci_plan = cls(
            cluster_info=cluster_info,
            registry=registry,
            dry_run=dry_run,
            grace_period_seconds=grace_period_seconds,
            keep_tags=keep_tags,
            max_deletes=max_deletes,
            owned_tags=owned_tags,
            sandbox_mode=sandbox_mode,
        )

        plantypes_prune_oci_plan.additional_properties = d
        return plantypes_prune_oci_plan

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
