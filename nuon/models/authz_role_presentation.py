from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.authz_role_grid_placement import AuthzRoleGridPlacement


T = TypeVar("T", bound="AuthzRolePresentation")


@_attrs_define
class AuthzRolePresentation:
    """
    Attributes:
        exclusions (list[str] | Unset):
        grid (AuthzRoleGridPlacement | Unset):
        summary (str | Unset):
    """

    exclusions: list[str] | Unset = UNSET
    grid: AuthzRoleGridPlacement | Unset = UNSET
    summary: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exclusions: list[str] | Unset = UNSET
        if not isinstance(self.exclusions, Unset):
            exclusions = self.exclusions

        grid: dict[str, Any] | Unset = UNSET
        if not isinstance(self.grid, Unset):
            grid = self.grid.to_dict()

        summary = self.summary

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if exclusions is not UNSET:
            field_dict["exclusions"] = exclusions
        if grid is not UNSET:
            field_dict["grid"] = grid
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.authz_role_grid_placement import AuthzRoleGridPlacement  # noqa: PLC0415

        d = dict(src_dict)
        exclusions = cast(list[str], d.pop("exclusions", UNSET))

        _grid = d.pop("grid", UNSET)
        grid: AuthzRoleGridPlacement | Unset
        if isinstance(_grid, Unset):
            grid = UNSET
        else:
            grid = AuthzRoleGridPlacement.from_dict(_grid)

        summary = d.pop("summary", UNSET)

        authz_role_presentation = cls(
            exclusions=exclusions,
            grid=grid,
            summary=summary,
        )

        authz_role_presentation.additional_properties = d
        return authz_role_presentation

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
