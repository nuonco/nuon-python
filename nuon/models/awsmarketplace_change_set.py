from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.awsmarketplace_change_summary import AwsmarketplaceChangeSummary
    from ..models.awsmarketplace_error_detail import AwsmarketplaceErrorDetail


T = TypeVar("T", bound="AwsmarketplaceChangeSet")


@_attrs_define
class AwsmarketplaceChangeSet:
    """
    Attributes:
        changes (list[AwsmarketplaceChangeSummary] | Unset):
        error_details (list[AwsmarketplaceErrorDetail] | Unset):
        errors (list[str] | Unset):
        failure_code (str | Unset):
        failure_description (str | Unset):
        id (str | Unset):
        name (str | Unset):
        status (str | Unset):
    """

    changes: list[AwsmarketplaceChangeSummary] | Unset = UNSET
    error_details: list[AwsmarketplaceErrorDetail] | Unset = UNSET
    errors: list[str] | Unset = UNSET
    failure_code: str | Unset = UNSET
    failure_description: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    status: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        changes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.changes, Unset):
            changes = []
            for changes_item_data in self.changes:
                changes_item = changes_item_data.to_dict()
                changes.append(changes_item)

        error_details: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.error_details, Unset):
            error_details = []
            for error_details_item_data in self.error_details:
                error_details_item = error_details_item_data.to_dict()
                error_details.append(error_details_item)

        errors: list[str] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors

        failure_code = self.failure_code

        failure_description = self.failure_description

        id = self.id

        name = self.name

        status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if changes is not UNSET:
            field_dict["changes"] = changes
        if error_details is not UNSET:
            field_dict["error_details"] = error_details
        if errors is not UNSET:
            field_dict["errors"] = errors
        if failure_code is not UNSET:
            field_dict["failure_code"] = failure_code
        if failure_description is not UNSET:
            field_dict["failure_description"] = failure_description
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.awsmarketplace_change_summary import AwsmarketplaceChangeSummary  # noqa: PLC0415
        from ..models.awsmarketplace_error_detail import AwsmarketplaceErrorDetail  # noqa: PLC0415

        d = dict(src_dict)
        _changes = d.pop("changes", UNSET)
        changes: list[AwsmarketplaceChangeSummary] | Unset = UNSET
        if _changes is not UNSET:
            changes = []
            for changes_item_data in _changes:
                changes_item = AwsmarketplaceChangeSummary.from_dict(changes_item_data)

                changes.append(changes_item)

        _error_details = d.pop("error_details", UNSET)
        error_details: list[AwsmarketplaceErrorDetail] | Unset = UNSET
        if _error_details is not UNSET:
            error_details = []
            for error_details_item_data in _error_details:
                error_details_item = AwsmarketplaceErrorDetail.from_dict(error_details_item_data)

                error_details.append(error_details_item)

        errors = cast(list[str], d.pop("errors", UNSET))

        failure_code = d.pop("failure_code", UNSET)

        failure_description = d.pop("failure_description", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        status = d.pop("status", UNSET)

        awsmarketplace_change_set = cls(
            changes=changes,
            error_details=error_details,
            errors=errors,
            failure_code=failure_code,
            failure_description=failure_description,
            id=id,
            name=name,
            status=status,
        )

        awsmarketplace_change_set.additional_properties = d
        return awsmarketplace_change_set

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
