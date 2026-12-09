from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.account_access_binding import AccountAccessBinding
    from ..models.account_access_capability import AccountAccessCapability


T = TypeVar("T", bound="AccountAccountAccess")


@_attrs_define
class AccountAccountAccess:
    """
    Attributes:
        account_id (str | Unset):
        bindings (list[AccountAccessBinding] | Unset):
        catalog_revision (str | Unset):
        manage (AccountAccessCapability | Unset):
        org_id (str | Unset):
        protected_bindings (list[AccountAccessBinding] | Unset):
        revision (str | Unset):
    """

    account_id: str | Unset = UNSET
    bindings: list[AccountAccessBinding] | Unset = UNSET
    catalog_revision: str | Unset = UNSET
    manage: AccountAccessCapability | Unset = UNSET
    org_id: str | Unset = UNSET
    protected_bindings: list[AccountAccessBinding] | Unset = UNSET
    revision: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bindings, Unset):
            bindings = []
            for bindings_item_data in self.bindings:
                bindings_item = bindings_item_data.to_dict()
                bindings.append(bindings_item)

        catalog_revision = self.catalog_revision

        manage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.manage, Unset):
            manage = self.manage.to_dict()

        org_id = self.org_id

        protected_bindings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.protected_bindings, Unset):
            protected_bindings = []
            for protected_bindings_item_data in self.protected_bindings:
                protected_bindings_item = protected_bindings_item_data.to_dict()
                protected_bindings.append(protected_bindings_item)

        revision = self.revision

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if bindings is not UNSET:
            field_dict["bindings"] = bindings
        if catalog_revision is not UNSET:
            field_dict["catalog_revision"] = catalog_revision
        if manage is not UNSET:
            field_dict["manage"] = manage
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if protected_bindings is not UNSET:
            field_dict["protected_bindings"] = protected_bindings
        if revision is not UNSET:
            field_dict["revision"] = revision

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.account_access_binding import AccountAccessBinding  # noqa: PLC0415
        from ..models.account_access_capability import AccountAccessCapability  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        _bindings = d.pop("bindings", UNSET)
        bindings: list[AccountAccessBinding] | Unset = UNSET
        if _bindings is not UNSET:
            bindings = []
            for bindings_item_data in _bindings:
                bindings_item = AccountAccessBinding.from_dict(bindings_item_data)

                bindings.append(bindings_item)

        catalog_revision = d.pop("catalog_revision", UNSET)

        _manage = d.pop("manage", UNSET)
        manage: AccountAccessCapability | Unset
        if isinstance(_manage, Unset):
            manage = UNSET
        else:
            manage = AccountAccessCapability.from_dict(_manage)

        org_id = d.pop("org_id", UNSET)

        _protected_bindings = d.pop("protected_bindings", UNSET)
        protected_bindings: list[AccountAccessBinding] | Unset = UNSET
        if _protected_bindings is not UNSET:
            protected_bindings = []
            for protected_bindings_item_data in _protected_bindings:
                protected_bindings_item = AccountAccessBinding.from_dict(protected_bindings_item_data)

                protected_bindings.append(protected_bindings_item)

        revision = d.pop("revision", UNSET)

        account_account_access = cls(
            account_id=account_id,
            bindings=bindings,
            catalog_revision=catalog_revision,
            manage=manage,
            org_id=org_id,
            protected_bindings=protected_bindings,
            revision=revision,
        )

        account_account_access.additional_properties = d
        return account_account_access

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
