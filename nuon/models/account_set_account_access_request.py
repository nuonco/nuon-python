from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_access_assignment import AccountAccessAssignment


T = TypeVar("T", bound="AccountSetAccountAccessRequest")


@_attrs_define
class AccountSetAccountAccessRequest:
    """
    Attributes:
        bindings (list[AccountAccessAssignment] | Unset):
        catalog_revision (str | Unset):
    """

    bindings: list[AccountAccessAssignment] | Unset = UNSET
    catalog_revision: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bindings, Unset):
            bindings = []
            for bindings_item_data in self.bindings:
                bindings_item = bindings_item_data.to_dict()
                bindings.append(bindings_item)

        catalog_revision = self.catalog_revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bindings is not UNSET:
            field_dict["bindings"] = bindings
        if catalog_revision is not UNSET:
            field_dict["catalog_revision"] = catalog_revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_access_assignment import AccountAccessAssignment  # noqa: PLC0415

        d = dict(src_dict)
        _bindings = d.pop("bindings", UNSET)
        bindings: list[AccountAccessAssignment] | Unset = UNSET
        if _bindings is not UNSET:
            bindings = []
            for bindings_item_data in _bindings:
                bindings_item = AccountAccessAssignment.from_dict(bindings_item_data)

                bindings.append(bindings_item)

        catalog_revision = d.pop("catalog_revision", UNSET)

        account_set_account_access_request = cls(
            bindings=bindings,
            catalog_revision=catalog_revision,
        )

        account_set_account_access_request.additional_properties = d
        return account_set_account_access_request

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
