from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.service_install_reconcile_run import ServiceInstallReconcileRun


T = TypeVar("T", bound="ServiceReconcileHistory")


@_attrs_define
class ServiceReconcileHistory:
    """
    Attributes:
        next_ (str | Unset):
        runs (list[ServiceInstallReconcileRun] | Unset):
    """

    next_: str | Unset = UNSET
    runs: list[ServiceInstallReconcileRun] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        next_ = self.next_

        runs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.runs, Unset):
            runs = []
            for runs_item_data in self.runs:
                runs_item = runs_item_data.to_dict()
                runs.append(runs_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if next_ is not UNSET:
            field_dict["next"] = next_
        if runs is not UNSET:
            field_dict["runs"] = runs

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.service_install_reconcile_run import ServiceInstallReconcileRun  # noqa: PLC0415

        d = dict(src_dict)
        next_ = d.pop("next", UNSET)

        _runs = d.pop("runs", UNSET)
        runs: list[ServiceInstallReconcileRun] | Unset = UNSET
        if _runs is not UNSET:
            runs = []
            for runs_item_data in _runs:
                runs_item = ServiceInstallReconcileRun.from_dict(runs_item_data)

                runs.append(runs_item)

        service_reconcile_history = cls(
            next_=next_,
            runs=runs,
        )

        service_reconcile_history.additional_properties = d
        return service_reconcile_history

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
