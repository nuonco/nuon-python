from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_composite_status import AppCompositeStatus
    from ..models.app_install_stack_version_custom_stacks_input_parameters_map import (
        AppInstallStackVersionCustomStacksInputParametersMap,
    )
    from ..models.app_install_stack_version_custom_stacks_output_map import AppInstallStackVersionCustomStacksOutputMap
    from ..models.app_install_stack_version_run import AppInstallStackVersionRun
    from ..models.callback_ref import CallbackRef
    from ..models.compositeerrors_composite_error_data import CompositeerrorsCompositeErrorData


T = TypeVar("T", bound="AppInstallStackVersion")


@_attrs_define
class AppInstallStackVersion:
    """
    Attributes:
        app_config_id (str | Unset):
        aws_bucket_key (str | Unset):
        aws_bucket_name (str | Unset): aws configuration parameters
        callback_ref (CallbackRef | Unset):
        checksum (str | Unset):
        composite_error (CompositeerrorsCompositeErrorData | Unset):
        composite_status (AppCompositeStatus | Unset):
        contents (str | Unset):
        created_at (str | Unset):
        created_by_id (str | Unset):
        custom_stacks_aws_bucket_key (str | Unset):
        custom_stacks_input_parameters_map (AppInstallStackVersionCustomStacksInputParametersMap | Unset):
        custom_stacks_output_map (AppInstallStackVersionCustomStacksOutputMap | Unset):
        custom_stacks_template_url (str | Unset):
        id (str | Unset):
        install_id (str | Unset):
        install_stack_id (str | Unset):
        org_id (str | Unset):
        phone_home_id (str | Unset):
        phone_home_url (str | Unset):
        quick_link_bucket_key (str | Unset): QuickLinkBucketKey is the deployment-stack wrapper an Azure subscription-
            scoped
            quick link points at (see arm.QuickLinkWrapper). QuickLinkUIDefBucketKey is
            the createUiDefinition appended as createUIDefinitionUri, so the portal pins
            the install's subscription and region.
        quick_link_ui_def_bucket_key (str | Unset):
        quick_link_url (str | Unset): QuickLinkURL opens the cloud console pre-loaded with this version's stack:
            CloudFormation quick-create on AWS, Deploy to Azure on Azure. Empty on GCP,
            on any install whose template bucket is unconfigured, and on an Azure install
            at resource group scope — the portal cannot create the resource group the
            root template needs, so there is no link to offer.
        runner_init_script_checksum (str | Unset):
        runner_init_script_url (str | Unset):
        runs (list[AppInstallStackVersionRun] | Unset):
        stack_name (str | Unset):
        template_url (str | Unset):
        terraform_checksum (str | Unset):
        terraform_contents (str | Unset): On AWS, the install workflow renders BOTH a CloudFormation template and
            a Terraform tfvars envelope. The CFN artifact lives in Contents/Checksum
            (and is uploaded to S3 with TemplateURL/QuickLinkURL); the Terraform
            artifact lives below. The dashboard shows both during the await step.
        updated_at (str | Unset):
    """

    app_config_id: str | Unset = UNSET
    aws_bucket_key: str | Unset = UNSET
    aws_bucket_name: str | Unset = UNSET
    callback_ref: CallbackRef | Unset = UNSET
    checksum: str | Unset = UNSET
    composite_error: CompositeerrorsCompositeErrorData | Unset = UNSET
    composite_status: AppCompositeStatus | Unset = UNSET
    contents: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by_id: str | Unset = UNSET
    custom_stacks_aws_bucket_key: str | Unset = UNSET
    custom_stacks_input_parameters_map: AppInstallStackVersionCustomStacksInputParametersMap | Unset = UNSET
    custom_stacks_output_map: AppInstallStackVersionCustomStacksOutputMap | Unset = UNSET
    custom_stacks_template_url: str | Unset = UNSET
    id: str | Unset = UNSET
    install_id: str | Unset = UNSET
    install_stack_id: str | Unset = UNSET
    org_id: str | Unset = UNSET
    phone_home_id: str | Unset = UNSET
    phone_home_url: str | Unset = UNSET
    quick_link_bucket_key: str | Unset = UNSET
    quick_link_ui_def_bucket_key: str | Unset = UNSET
    quick_link_url: str | Unset = UNSET
    runner_init_script_checksum: str | Unset = UNSET
    runner_init_script_url: str | Unset = UNSET
    runs: list[AppInstallStackVersionRun] | Unset = UNSET
    stack_name: str | Unset = UNSET
    template_url: str | Unset = UNSET
    terraform_checksum: str | Unset = UNSET
    terraform_contents: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_config_id = self.app_config_id

        aws_bucket_key = self.aws_bucket_key

        aws_bucket_name = self.aws_bucket_name

        callback_ref: dict[str, Any] | Unset = UNSET
        if not isinstance(self.callback_ref, Unset):
            callback_ref = self.callback_ref.to_dict()

        checksum = self.checksum

        composite_error: dict[str, Any] | Unset = UNSET
        if not isinstance(self.composite_error, Unset):
            composite_error = self.composite_error.to_dict()

        composite_status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.composite_status, Unset):
            composite_status = self.composite_status.to_dict()

        contents = self.contents

        created_at = self.created_at

        created_by_id = self.created_by_id

        custom_stacks_aws_bucket_key = self.custom_stacks_aws_bucket_key

        custom_stacks_input_parameters_map: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_stacks_input_parameters_map, Unset):
            custom_stacks_input_parameters_map = self.custom_stacks_input_parameters_map.to_dict()

        custom_stacks_output_map: dict[str, Any] | Unset = UNSET
        if not isinstance(self.custom_stacks_output_map, Unset):
            custom_stacks_output_map = self.custom_stacks_output_map.to_dict()

        custom_stacks_template_url = self.custom_stacks_template_url

        id = self.id

        install_id = self.install_id

        install_stack_id = self.install_stack_id

        org_id = self.org_id

        phone_home_id = self.phone_home_id

        phone_home_url = self.phone_home_url

        quick_link_bucket_key = self.quick_link_bucket_key

        quick_link_ui_def_bucket_key = self.quick_link_ui_def_bucket_key

        quick_link_url = self.quick_link_url

        runner_init_script_checksum = self.runner_init_script_checksum

        runner_init_script_url = self.runner_init_script_url

        runs: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.runs, Unset):
            runs = []
            for runs_item_data in self.runs:
                runs_item = runs_item_data.to_dict()
                runs.append(runs_item)

        stack_name = self.stack_name

        template_url = self.template_url

        terraform_checksum = self.terraform_checksum

        terraform_contents = self.terraform_contents

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_config_id is not UNSET:
            field_dict["app_config_id"] = app_config_id
        if aws_bucket_key is not UNSET:
            field_dict["aws_bucket_key"] = aws_bucket_key
        if aws_bucket_name is not UNSET:
            field_dict["aws_bucket_name"] = aws_bucket_name
        if callback_ref is not UNSET:
            field_dict["callback_ref"] = callback_ref
        if checksum is not UNSET:
            field_dict["checksum"] = checksum
        if composite_error is not UNSET:
            field_dict["composite_error"] = composite_error
        if composite_status is not UNSET:
            field_dict["composite_status"] = composite_status
        if contents is not UNSET:
            field_dict["contents"] = contents
        if created_at is not UNSET:
            field_dict["created_at"] = created_at
        if created_by_id is not UNSET:
            field_dict["created_by_id"] = created_by_id
        if custom_stacks_aws_bucket_key is not UNSET:
            field_dict["custom_stacks_aws_bucket_key"] = custom_stacks_aws_bucket_key
        if custom_stacks_input_parameters_map is not UNSET:
            field_dict["custom_stacks_input_parameters_map"] = custom_stacks_input_parameters_map
        if custom_stacks_output_map is not UNSET:
            field_dict["custom_stacks_output_map"] = custom_stacks_output_map
        if custom_stacks_template_url is not UNSET:
            field_dict["custom_stacks_template_url"] = custom_stacks_template_url
        if id is not UNSET:
            field_dict["id"] = id
        if install_id is not UNSET:
            field_dict["install_id"] = install_id
        if install_stack_id is not UNSET:
            field_dict["install_stack_id"] = install_stack_id
        if org_id is not UNSET:
            field_dict["org_id"] = org_id
        if phone_home_id is not UNSET:
            field_dict["phone_home_id"] = phone_home_id
        if phone_home_url is not UNSET:
            field_dict["phone_home_url"] = phone_home_url
        if quick_link_bucket_key is not UNSET:
            field_dict["quick_link_bucket_key"] = quick_link_bucket_key
        if quick_link_ui_def_bucket_key is not UNSET:
            field_dict["quick_link_ui_def_bucket_key"] = quick_link_ui_def_bucket_key
        if quick_link_url is not UNSET:
            field_dict["quick_link_url"] = quick_link_url
        if runner_init_script_checksum is not UNSET:
            field_dict["runner_init_script_checksum"] = runner_init_script_checksum
        if runner_init_script_url is not UNSET:
            field_dict["runner_init_script_url"] = runner_init_script_url
        if runs is not UNSET:
            field_dict["runs"] = runs
        if stack_name is not UNSET:
            field_dict["stack_name"] = stack_name
        if template_url is not UNSET:
            field_dict["template_url"] = template_url
        if terraform_checksum is not UNSET:
            field_dict["terraform_checksum"] = terraform_checksum
        if terraform_contents is not UNSET:
            field_dict["terraform_contents"] = terraform_contents
        if updated_at is not UNSET:
            field_dict["updated_at"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_composite_status import AppCompositeStatus  # noqa: PLC0415
        from ..models.app_install_stack_version_custom_stacks_input_parameters_map import (
            AppInstallStackVersionCustomStacksInputParametersMap,  # noqa: PLC0415
        )
        from ..models.app_install_stack_version_custom_stacks_output_map import (
            AppInstallStackVersionCustomStacksOutputMap,  # noqa: PLC0415
        )
        from ..models.app_install_stack_version_run import AppInstallStackVersionRun  # noqa: PLC0415
        from ..models.callback_ref import CallbackRef  # noqa: PLC0415
        from ..models.compositeerrors_composite_error_data import CompositeerrorsCompositeErrorData  # noqa: PLC0415

        d = dict(src_dict)
        app_config_id = d.pop("app_config_id", UNSET)

        aws_bucket_key = d.pop("aws_bucket_key", UNSET)

        aws_bucket_name = d.pop("aws_bucket_name", UNSET)

        _callback_ref = d.pop("callback_ref", UNSET)
        callback_ref: CallbackRef | Unset
        if isinstance(_callback_ref, Unset):
            callback_ref = UNSET
        else:
            callback_ref = CallbackRef.from_dict(_callback_ref)

        checksum = d.pop("checksum", UNSET)

        _composite_error = d.pop("composite_error", UNSET)
        composite_error: CompositeerrorsCompositeErrorData | Unset
        if isinstance(_composite_error, Unset):
            composite_error = UNSET
        else:
            composite_error = CompositeerrorsCompositeErrorData.from_dict(_composite_error)

        _composite_status = d.pop("composite_status", UNSET)
        composite_status: AppCompositeStatus | Unset
        if isinstance(_composite_status, Unset):
            composite_status = UNSET
        else:
            composite_status = AppCompositeStatus.from_dict(_composite_status)

        contents = d.pop("contents", UNSET)

        created_at = d.pop("created_at", UNSET)

        created_by_id = d.pop("created_by_id", UNSET)

        custom_stacks_aws_bucket_key = d.pop("custom_stacks_aws_bucket_key", UNSET)

        _custom_stacks_input_parameters_map = d.pop("custom_stacks_input_parameters_map", UNSET)
        custom_stacks_input_parameters_map: AppInstallStackVersionCustomStacksInputParametersMap | Unset
        if isinstance(_custom_stacks_input_parameters_map, Unset):
            custom_stacks_input_parameters_map = UNSET
        else:
            custom_stacks_input_parameters_map = AppInstallStackVersionCustomStacksInputParametersMap.from_dict(
                _custom_stacks_input_parameters_map
            )

        _custom_stacks_output_map = d.pop("custom_stacks_output_map", UNSET)
        custom_stacks_output_map: AppInstallStackVersionCustomStacksOutputMap | Unset
        if isinstance(_custom_stacks_output_map, Unset):
            custom_stacks_output_map = UNSET
        else:
            custom_stacks_output_map = AppInstallStackVersionCustomStacksOutputMap.from_dict(_custom_stacks_output_map)

        custom_stacks_template_url = d.pop("custom_stacks_template_url", UNSET)

        id = d.pop("id", UNSET)

        install_id = d.pop("install_id", UNSET)

        install_stack_id = d.pop("install_stack_id", UNSET)

        org_id = d.pop("org_id", UNSET)

        phone_home_id = d.pop("phone_home_id", UNSET)

        phone_home_url = d.pop("phone_home_url", UNSET)

        quick_link_bucket_key = d.pop("quick_link_bucket_key", UNSET)

        quick_link_ui_def_bucket_key = d.pop("quick_link_ui_def_bucket_key", UNSET)

        quick_link_url = d.pop("quick_link_url", UNSET)

        runner_init_script_checksum = d.pop("runner_init_script_checksum", UNSET)

        runner_init_script_url = d.pop("runner_init_script_url", UNSET)

        _runs = d.pop("runs", UNSET)
        runs: list[AppInstallStackVersionRun] | Unset = UNSET
        if _runs is not UNSET:
            runs = []
            for runs_item_data in _runs:
                runs_item = AppInstallStackVersionRun.from_dict(runs_item_data)

                runs.append(runs_item)

        stack_name = d.pop("stack_name", UNSET)

        template_url = d.pop("template_url", UNSET)

        terraform_checksum = d.pop("terraform_checksum", UNSET)

        terraform_contents = d.pop("terraform_contents", UNSET)

        updated_at = d.pop("updated_at", UNSET)

        app_install_stack_version = cls(
            app_config_id=app_config_id,
            aws_bucket_key=aws_bucket_key,
            aws_bucket_name=aws_bucket_name,
            callback_ref=callback_ref,
            checksum=checksum,
            composite_error=composite_error,
            composite_status=composite_status,
            contents=contents,
            created_at=created_at,
            created_by_id=created_by_id,
            custom_stacks_aws_bucket_key=custom_stacks_aws_bucket_key,
            custom_stacks_input_parameters_map=custom_stacks_input_parameters_map,
            custom_stacks_output_map=custom_stacks_output_map,
            custom_stacks_template_url=custom_stacks_template_url,
            id=id,
            install_id=install_id,
            install_stack_id=install_stack_id,
            org_id=org_id,
            phone_home_id=phone_home_id,
            phone_home_url=phone_home_url,
            quick_link_bucket_key=quick_link_bucket_key,
            quick_link_ui_def_bucket_key=quick_link_ui_def_bucket_key,
            quick_link_url=quick_link_url,
            runner_init_script_checksum=runner_init_script_checksum,
            runner_init_script_url=runner_init_script_url,
            runs=runs,
            stack_name=stack_name,
            template_url=template_url,
            terraform_checksum=terraform_checksum,
            terraform_contents=terraform_contents,
            updated_at=updated_at,
        )

        app_install_stack_version.additional_properties = d
        return app_install_stack_version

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
