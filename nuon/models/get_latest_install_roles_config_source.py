from enum import StrEnum


class GetLatestInstallRolesConfigSource(StrEnum):
    ACTIVE = "active"
    APPLIED_STACK = "applied_stack"

    def __str__(self) -> str:
        return str(self.value)
