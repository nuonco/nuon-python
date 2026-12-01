from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.configs_oci_registry_type import ConfigsOCIRegistryType
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.configs_acr_app_registration import ConfigsACRAppRegistration
    from ..models.configs_oci_registry_auth import ConfigsOCIRegistryAuth
    from ..models.github_com_nuonco_nuon_pkg_aws_credentials_config import GithubComNuoncoNuonPkgAwsCredentialsConfig
    from ..models.github_com_nuonco_nuon_pkg_azure_credentials_config import (
        GithubComNuoncoNuonPkgAzureCredentialsConfig,
    )


T = TypeVar("T", bound="ConfigsOCIRegistryRepository")


@_attrs_define
class ConfigsOCIRegistryRepository:
    """
    Attributes:
        acrapp_registration (ConfigsACRAppRegistration | Unset):
        acrauth (GithubComNuoncoNuonPkgAzureCredentialsConfig | Unset):
        ecrauth (GithubComNuoncoNuonPkgAwsCredentialsConfig | Unset):
        login_server (str | Unset):
        managed_credential (bool | Unset): ManagedCredential means the plan carries no credential; the runner mints
            one per job through the runner API.
        ociauth (ConfigsOCIRegistryAuth | Unset):
        plugin (str | Unset):
        region (str | Unset):
        registry_type (ConfigsOCIRegistryType | Unset):
        repository (str | Unset): based on the type of access, either the repository (ecr) or login server (acr) will be
            provided.
        service_account_email (str | Unset):
        workload_identity_provider (str | Unset):
    """

    acrapp_registration: ConfigsACRAppRegistration | Unset = UNSET
    acrauth: GithubComNuoncoNuonPkgAzureCredentialsConfig | Unset = UNSET
    ecrauth: GithubComNuoncoNuonPkgAwsCredentialsConfig | Unset = UNSET
    login_server: str | Unset = UNSET
    managed_credential: bool | Unset = UNSET
    ociauth: ConfigsOCIRegistryAuth | Unset = UNSET
    plugin: str | Unset = UNSET
    region: str | Unset = UNSET
    registry_type: ConfigsOCIRegistryType | Unset = UNSET
    repository: str | Unset = UNSET
    service_account_email: str | Unset = UNSET
    workload_identity_provider: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        acrapp_registration: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acrapp_registration, Unset):
            acrapp_registration = self.acrapp_registration.to_dict()

        acrauth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.acrauth, Unset):
            acrauth = self.acrauth.to_dict()

        ecrauth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ecrauth, Unset):
            ecrauth = self.ecrauth.to_dict()

        login_server = self.login_server

        managed_credential = self.managed_credential

        ociauth: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ociauth, Unset):
            ociauth = self.ociauth.to_dict()

        plugin = self.plugin

        region = self.region

        registry_type: str | Unset = UNSET
        if not isinstance(self.registry_type, Unset):
            registry_type = self.registry_type.value

        repository = self.repository

        service_account_email = self.service_account_email

        workload_identity_provider = self.workload_identity_provider

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if acrapp_registration is not UNSET:
            field_dict["acrappRegistration"] = acrapp_registration
        if acrauth is not UNSET:
            field_dict["acrauth"] = acrauth
        if ecrauth is not UNSET:
            field_dict["ecrauth"] = ecrauth
        if login_server is not UNSET:
            field_dict["loginServer"] = login_server
        if managed_credential is not UNSET:
            field_dict["managedCredential"] = managed_credential
        if ociauth is not UNSET:
            field_dict["ociauth"] = ociauth
        if plugin is not UNSET:
            field_dict["plugin"] = plugin
        if region is not UNSET:
            field_dict["region"] = region
        if registry_type is not UNSET:
            field_dict["registryType"] = registry_type
        if repository is not UNSET:
            field_dict["repository"] = repository
        if service_account_email is not UNSET:
            field_dict["serviceAccountEmail"] = service_account_email
        if workload_identity_provider is not UNSET:
            field_dict["workloadIdentityProvider"] = workload_identity_provider

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.configs_acr_app_registration import ConfigsACRAppRegistration  # noqa: PLC0415
        from ..models.configs_oci_registry_auth import ConfigsOCIRegistryAuth  # noqa: PLC0415
        from ..models.github_com_nuonco_nuon_pkg_aws_credentials_config import (
            GithubComNuoncoNuonPkgAwsCredentialsConfig,  # noqa: PLC0415
        )
        from ..models.github_com_nuonco_nuon_pkg_azure_credentials_config import (
            GithubComNuoncoNuonPkgAzureCredentialsConfig,  # noqa: PLC0415
        )

        d = dict(src_dict)
        _acrapp_registration = d.pop("acrappRegistration", UNSET)
        acrapp_registration: ConfigsACRAppRegistration | Unset
        if isinstance(_acrapp_registration, Unset):
            acrapp_registration = UNSET
        else:
            acrapp_registration = ConfigsACRAppRegistration.from_dict(_acrapp_registration)

        _acrauth = d.pop("acrauth", UNSET)
        acrauth: GithubComNuoncoNuonPkgAzureCredentialsConfig | Unset
        if isinstance(_acrauth, Unset):
            acrauth = UNSET
        else:
            acrauth = GithubComNuoncoNuonPkgAzureCredentialsConfig.from_dict(_acrauth)

        _ecrauth = d.pop("ecrauth", UNSET)
        ecrauth: GithubComNuoncoNuonPkgAwsCredentialsConfig | Unset
        if isinstance(_ecrauth, Unset):
            ecrauth = UNSET
        else:
            ecrauth = GithubComNuoncoNuonPkgAwsCredentialsConfig.from_dict(_ecrauth)

        login_server = d.pop("loginServer", UNSET)

        managed_credential = d.pop("managedCredential", UNSET)

        _ociauth = d.pop("ociauth", UNSET)
        ociauth: ConfigsOCIRegistryAuth | Unset
        if isinstance(_ociauth, Unset):
            ociauth = UNSET
        else:
            ociauth = ConfigsOCIRegistryAuth.from_dict(_ociauth)

        plugin = d.pop("plugin", UNSET)

        region = d.pop("region", UNSET)

        _registry_type = d.pop("registryType", UNSET)
        registry_type: ConfigsOCIRegistryType | Unset
        if isinstance(_registry_type, Unset):
            registry_type = UNSET
        else:
            registry_type = ConfigsOCIRegistryType(_registry_type)

        repository = d.pop("repository", UNSET)

        service_account_email = d.pop("serviceAccountEmail", UNSET)

        workload_identity_provider = d.pop("workloadIdentityProvider", UNSET)

        configs_oci_registry_repository = cls(
            acrapp_registration=acrapp_registration,
            acrauth=acrauth,
            ecrauth=ecrauth,
            login_server=login_server,
            managed_credential=managed_credential,
            ociauth=ociauth,
            plugin=plugin,
            region=region,
            registry_type=registry_type,
            repository=repository,
            service_account_email=service_account_email,
            workload_identity_provider=workload_identity_provider,
        )

        configs_oci_registry_repository.additional_properties = d
        return configs_oci_registry_repository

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
