from enum import StrEnum


class ServiceSetInstallReconcileFreezeRequestScope(StrEnum):
    BOTH = "both"
    DEPENDENTS = "dependents"
    RELEASE = "release"
    RESOURCE = "resource"

    def __str__(self) -> str:
        return str(self.value)
