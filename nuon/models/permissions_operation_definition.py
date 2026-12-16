from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.permissions_operation_domain import PermissionsOperationDomain
from ..models.permissions_operation_id import PermissionsOperationID
from ..models.permissions_resource_kind import PermissionsResourceKind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.permissions_operation_caution import PermissionsOperationCaution


T = TypeVar("T", bound="PermissionsOperationDefinition")


@_attrs_define
class PermissionsOperationDefinition:
    """
    Attributes:
        cautions (list[PermissionsOperationCaution] | Unset):
        description (str | Unset):
        domain (PermissionsOperationDomain | Unset):
        id (PermissionsOperationID | Unset):
        scopes (list[PermissionsResourceKind] | Unset): Scopes lists the resource kinds at which this permission can be
            bound.
        targets (list[PermissionsResourceKind] | Unset): Targets lists the resource kinds this operation acts on.
        title (str | Unset):
    """

    cautions: list[PermissionsOperationCaution] | Unset = UNSET
    description: str | Unset = UNSET
    domain: PermissionsOperationDomain | Unset = UNSET
    id: PermissionsOperationID | Unset = UNSET
    scopes: list[PermissionsResourceKind] | Unset = UNSET
    targets: list[PermissionsResourceKind] | Unset = UNSET
    title: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cautions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cautions, Unset):
            cautions = []
            for cautions_item_data in self.cautions:
                cautions_item = cautions_item_data.to_dict()
                cautions.append(cautions_item)

        description = self.description

        domain: str | Unset = UNSET
        if not isinstance(self.domain, Unset):
            domain = self.domain.value

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = self.id.value

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = []
            for scopes_item_data in self.scopes:
                scopes_item = scopes_item_data.value
                scopes.append(scopes_item)

        targets: list[str] | Unset = UNSET
        if not isinstance(self.targets, Unset):
            targets = []
            for targets_item_data in self.targets:
                targets_item = targets_item_data.value
                targets.append(targets_item)

        title = self.title

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cautions is not UNSET:
            field_dict["cautions"] = cautions
        if description is not UNSET:
            field_dict["description"] = description
        if domain is not UNSET:
            field_dict["domain"] = domain
        if id is not UNSET:
            field_dict["id"] = id
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if targets is not UNSET:
            field_dict["targets"] = targets
        if title is not UNSET:
            field_dict["title"] = title

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.permissions_operation_caution import PermissionsOperationCaution  # noqa: PLC0415

        d = dict(src_dict)
        _cautions = d.pop("cautions", UNSET)
        cautions: list[PermissionsOperationCaution] | Unset = UNSET
        if _cautions is not UNSET:
            cautions = []
            for cautions_item_data in _cautions:
                cautions_item = PermissionsOperationCaution.from_dict(cautions_item_data)

                cautions.append(cautions_item)

        description = d.pop("description", UNSET)

        _domain = d.pop("domain", UNSET)
        domain: PermissionsOperationDomain | Unset
        if isinstance(_domain, Unset):
            domain = UNSET
        else:
            domain = PermissionsOperationDomain(_domain)

        _id = d.pop("id", UNSET)
        id: PermissionsOperationID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = PermissionsOperationID(_id)

        _scopes = d.pop("scopes", UNSET)
        scopes: list[PermissionsResourceKind] | Unset = UNSET
        if _scopes is not UNSET:
            scopes = []
            for scopes_item_data in _scopes:
                scopes_item = PermissionsResourceKind(scopes_item_data)

                scopes.append(scopes_item)

        _targets = d.pop("targets", UNSET)
        targets: list[PermissionsResourceKind] | Unset = UNSET
        if _targets is not UNSET:
            targets = []
            for targets_item_data in _targets:
                targets_item = PermissionsResourceKind(targets_item_data)

                targets.append(targets_item)

        title = d.pop("title", UNSET)

        permissions_operation_definition = cls(
            cautions=cautions,
            description=description,
            domain=domain,
            id=id,
            scopes=scopes,
            targets=targets,
            title=title,
        )

        permissions_operation_definition.additional_properties = d
        return permissions_operation_definition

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
