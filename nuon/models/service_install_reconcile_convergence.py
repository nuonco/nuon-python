from enum import StrEnum


class ServiceInstallReconcileConvergence(StrEnum):
    DRIFTED = "drifted"
    IN_SYNC = "in-sync"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return str(self.value)
