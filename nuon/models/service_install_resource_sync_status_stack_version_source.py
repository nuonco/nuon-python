from enum import StrEnum


class ServiceInstallResourceSyncStatusStackVersionSource(StrEnum):
    INSTALL_RESOURCE_SYNC_STATUS_STACK_VERSION_SOURCE_INFERRED = "inferred"
    INSTALL_RESOURCE_SYNC_STATUS_STACK_VERSION_SOURCE_RECORDED = "recorded"

    def __str__(self) -> str:
        return str(self.value)
