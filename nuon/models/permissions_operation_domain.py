from enum import StrEnum


class PermissionsOperationDomain(StrEnum):
    DOMAIN_ACCESS = "access"
    DOMAIN_ACTIONS = "actions"
    DOMAIN_APPS = "apps"
    DOMAIN_INFRASTRUCTURE = "infrastructure"
    DOMAIN_INSTALLS = "installs"
    DOMAIN_INTEGRATIONS = "integrations"
    DOMAIN_OBSERVABILITY = "observability"
    DOMAIN_ORGANIZATION = "organization"
    DOMAIN_RUNNERS = "runners"
    DOMAIN_TRIGGERS = "triggers"

    def __str__(self) -> str:
        return str(self.value)
