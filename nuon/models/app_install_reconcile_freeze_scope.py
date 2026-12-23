from enum import StrEnum


class AppInstallReconcileFreezeScope(StrEnum):
    BOTH = "both"
    DEPENDENTS = "dependents"
    RESOURCE = "resource"

    def __str__(self) -> str:
        return str(self.value)
