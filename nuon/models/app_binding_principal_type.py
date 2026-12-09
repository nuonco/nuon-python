from enum import StrEnum


class AppBindingPrincipalType(StrEnum):
    BINDING_PRINCIPAL_ACCOUNT = "account"

    def __str__(self) -> str:
        return str(self.value)
