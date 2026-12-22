from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_aws_stack_outputs_break_glass_role_arns import AppAWSStackOutputsBreakGlassRoleArns
    from ..models.app_aws_stack_outputs_custom_role_arns import AppAWSStackOutputsCustomRoleArns
    from ..models.app_aws_stack_outputs_install_inputs import AppAWSStackOutputsInstallInputs
    from ..models.app_aws_stack_outputs_named_policy_arns import AppAWSStackOutputsNamedPolicyArns
    from ..models.app_aws_stack_outputs_workload_boundary_arns import AppAWSStackOutputsWorkloadBoundaryArns


T = TypeVar("T", bound="AppAWSStackOutputs")


@_attrs_define
class AppAWSStackOutputs:
    """
    Attributes:
        account_id (str | Unset):
        break_glass_role_arns (AppAWSStackOutputsBreakGlassRoleArns | Unset):
        custom_role_arns (AppAWSStackOutputsCustomRoleArns | Unset):
        deprovision_iam_role_arn (str | Unset):
        install_inputs (AppAWSStackOutputsInstallInputs | Unset):
        maintenance_iam_role_arn (str | Unset):
        named_policy_arns (AppAWSStackOutputsNamedPolicyArns | Unset):
        private_subnets (list[str] | Unset):
        provision_iam_role_arn (str | Unset):
        public_subnets (list[str] | Unset):
        region (str | Unset):
        runner_enabled (bool | Unset): Nil when the stack predates the runner_enabled variable, which must read
            as enabled rather than disabled.
        runner_iam_role_arn (str | Unset):
        runner_subnet (str | Unset):
        vpc_id (str | Unset):
        workload_boundary_arn (str | Unset):
        workload_boundary_arns (AppAWSStackOutputsWorkloadBoundaryArns | Unset):
    """

    account_id: str | Unset = UNSET
    break_glass_role_arns: AppAWSStackOutputsBreakGlassRoleArns | Unset = UNSET
    custom_role_arns: AppAWSStackOutputsCustomRoleArns | Unset = UNSET
    deprovision_iam_role_arn: str | Unset = UNSET
    install_inputs: AppAWSStackOutputsInstallInputs | Unset = UNSET
    maintenance_iam_role_arn: str | Unset = UNSET
    named_policy_arns: AppAWSStackOutputsNamedPolicyArns | Unset = UNSET
    private_subnets: list[str] | Unset = UNSET
    provision_iam_role_arn: str | Unset = UNSET
    public_subnets: list[str] | Unset = UNSET
    region: str | Unset = UNSET
    runner_enabled: bool | Unset = UNSET
    runner_iam_role_arn: str | Unset = UNSET
    runner_subnet: str | Unset = UNSET
    vpc_id: str | Unset = UNSET
    workload_boundary_arn: str | Unset = UNSET
    workload_boundary_arns: AppAWSStackOutputsWorkloadBoundaryArns | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        break_glass_role_arns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.break_glass_role_arns, Unset):
            break_glass_role_arns = self.break_glass_role_arns.to_dict()

        custom_role_arns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_role_arns, Unset):
            custom_role_arns = self.custom_role_arns.to_dict()

        deprovision_iam_role_arn = self.deprovision_iam_role_arn

        install_inputs: dict[str, Any] | Unset = UNSET
        if not isinstance(self.install_inputs, Unset):
            install_inputs = self.install_inputs.to_dict()

        maintenance_iam_role_arn = self.maintenance_iam_role_arn

        named_policy_arns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.named_policy_arns, Unset):
            named_policy_arns = self.named_policy_arns.to_dict()

        private_subnets: list[str] | Unset = UNSET
        if not isinstance(self.private_subnets, Unset):
            private_subnets = self.private_subnets

        provision_iam_role_arn = self.provision_iam_role_arn

        public_subnets: list[str] | Unset = UNSET
        if not isinstance(self.public_subnets, Unset):
            public_subnets = self.public_subnets

        region = self.region

        runner_enabled = self.runner_enabled

        runner_iam_role_arn = self.runner_iam_role_arn

        runner_subnet = self.runner_subnet

        vpc_id = self.vpc_id

        workload_boundary_arn = self.workload_boundary_arn

        workload_boundary_arns: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workload_boundary_arns, Unset):
            workload_boundary_arns = self.workload_boundary_arns.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["account_id"] = account_id
        if break_glass_role_arns is not UNSET:
            field_dict["break_glass_role_arns"] = break_glass_role_arns
        if custom_role_arns is not UNSET:
            field_dict["custom_role_arns"] = custom_role_arns
        if deprovision_iam_role_arn is not UNSET:
            field_dict["deprovision_iam_role_arn"] = deprovision_iam_role_arn
        if install_inputs is not UNSET:
            field_dict["install_inputs"] = install_inputs
        if maintenance_iam_role_arn is not UNSET:
            field_dict["maintenance_iam_role_arn"] = maintenance_iam_role_arn
        if named_policy_arns is not UNSET:
            field_dict["named_policy_arns"] = named_policy_arns
        if private_subnets is not UNSET:
            field_dict["private_subnets"] = private_subnets
        if provision_iam_role_arn is not UNSET:
            field_dict["provision_iam_role_arn"] = provision_iam_role_arn
        if public_subnets is not UNSET:
            field_dict["public_subnets"] = public_subnets
        if region is not UNSET:
            field_dict["region"] = region
        if runner_enabled is not UNSET:
            field_dict["runner_enabled"] = runner_enabled
        if runner_iam_role_arn is not UNSET:
            field_dict["runner_iam_role_arn"] = runner_iam_role_arn
        if runner_subnet is not UNSET:
            field_dict["runner_subnet"] = runner_subnet
        if vpc_id is not UNSET:
            field_dict["vpc_id"] = vpc_id
        if workload_boundary_arn is not UNSET:
            field_dict["workload_boundary_arn"] = workload_boundary_arn
        if workload_boundary_arns is not UNSET:
            field_dict["workload_boundary_arns"] = workload_boundary_arns

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_aws_stack_outputs_break_glass_role_arns import AppAWSStackOutputsBreakGlassRoleArns  # noqa: PLC0415
        from ..models.app_aws_stack_outputs_custom_role_arns import AppAWSStackOutputsCustomRoleArns  # noqa: PLC0415
        from ..models.app_aws_stack_outputs_install_inputs import AppAWSStackOutputsInstallInputs  # noqa: PLC0415
        from ..models.app_aws_stack_outputs_named_policy_arns import AppAWSStackOutputsNamedPolicyArns  # noqa: PLC0415
        from ..models.app_aws_stack_outputs_workload_boundary_arns import AppAWSStackOutputsWorkloadBoundaryArns  # noqa: PLC0415

        d = dict(src_dict)
        account_id = d.pop("account_id", UNSET)

        _break_glass_role_arns = d.pop("break_glass_role_arns", UNSET)
        break_glass_role_arns: AppAWSStackOutputsBreakGlassRoleArns | Unset
        if isinstance(_break_glass_role_arns, Unset):
            break_glass_role_arns = UNSET
        else:
            break_glass_role_arns = AppAWSStackOutputsBreakGlassRoleArns.from_dict(_break_glass_role_arns)

        _custom_role_arns = d.pop("custom_role_arns", UNSET)
        custom_role_arns: AppAWSStackOutputsCustomRoleArns | Unset
        if isinstance(_custom_role_arns, Unset):
            custom_role_arns = UNSET
        else:
            custom_role_arns = AppAWSStackOutputsCustomRoleArns.from_dict(_custom_role_arns)

        deprovision_iam_role_arn = d.pop("deprovision_iam_role_arn", UNSET)

        _install_inputs = d.pop("install_inputs", UNSET)
        install_inputs: AppAWSStackOutputsInstallInputs | Unset
        if isinstance(_install_inputs, Unset):
            install_inputs = UNSET
        else:
            install_inputs = AppAWSStackOutputsInstallInputs.from_dict(_install_inputs)

        maintenance_iam_role_arn = d.pop("maintenance_iam_role_arn", UNSET)

        _named_policy_arns = d.pop("named_policy_arns", UNSET)
        named_policy_arns: AppAWSStackOutputsNamedPolicyArns | Unset
        if isinstance(_named_policy_arns, Unset):
            named_policy_arns = UNSET
        else:
            named_policy_arns = AppAWSStackOutputsNamedPolicyArns.from_dict(_named_policy_arns)

        private_subnets = cast(list[str], d.pop("private_subnets", UNSET))

        provision_iam_role_arn = d.pop("provision_iam_role_arn", UNSET)

        public_subnets = cast(list[str], d.pop("public_subnets", UNSET))

        region = d.pop("region", UNSET)

        runner_enabled = d.pop("runner_enabled", UNSET)

        runner_iam_role_arn = d.pop("runner_iam_role_arn", UNSET)

        runner_subnet = d.pop("runner_subnet", UNSET)

        vpc_id = d.pop("vpc_id", UNSET)

        workload_boundary_arn = d.pop("workload_boundary_arn", UNSET)

        _workload_boundary_arns = d.pop("workload_boundary_arns", UNSET)
        workload_boundary_arns: AppAWSStackOutputsWorkloadBoundaryArns | Unset
        if isinstance(_workload_boundary_arns, Unset):
            workload_boundary_arns = UNSET
        else:
            workload_boundary_arns = AppAWSStackOutputsWorkloadBoundaryArns.from_dict(_workload_boundary_arns)

        app_aws_stack_outputs = cls(
            account_id=account_id,
            break_glass_role_arns=break_glass_role_arns,
            custom_role_arns=custom_role_arns,
            deprovision_iam_role_arn=deprovision_iam_role_arn,
            install_inputs=install_inputs,
            maintenance_iam_role_arn=maintenance_iam_role_arn,
            named_policy_arns=named_policy_arns,
            private_subnets=private_subnets,
            provision_iam_role_arn=provision_iam_role_arn,
            public_subnets=public_subnets,
            region=region,
            runner_enabled=runner_enabled,
            runner_iam_role_arn=runner_iam_role_arn,
            runner_subnet=runner_subnet,
            vpc_id=vpc_id,
            workload_boundary_arn=workload_boundary_arn,
            workload_boundary_arns=workload_boundary_arns,
        )

        app_aws_stack_outputs.additional_properties = d
        return app_aws_stack_outputs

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
