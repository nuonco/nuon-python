from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ServiceStageAWSMarketplacePackageRequest")


@_attrs_define
class ServiceStageAWSMarketplacePackageRequest:
    """
    Attributes:
        agreement_check_url (str | Unset):
        force (bool | Unset):
        submit (bool | Unset):
    """

    agreement_check_url: str | Unset = UNSET
    force: bool | Unset = UNSET
    submit: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        agreement_check_url = self.agreement_check_url

        force = self.force

        submit = self.submit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if agreement_check_url is not UNSET:
            field_dict["agreement_check_url"] = agreement_check_url
        if force is not UNSET:
            field_dict["force"] = force
        if submit is not UNSET:
            field_dict["submit"] = submit

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        agreement_check_url = d.pop("agreement_check_url", UNSET)

        force = d.pop("force", UNSET)

        submit = d.pop("submit", UNSET)

        service_stage_aws_marketplace_package_request = cls(
            agreement_check_url=agreement_check_url,
            force=force,
            submit=submit,
        )

        service_stage_aws_marketplace_package_request.additional_properties = d
        return service_stage_aws_marketplace_package_request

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
