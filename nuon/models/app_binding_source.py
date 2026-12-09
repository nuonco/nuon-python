from enum import StrEnum


class AppBindingSource(StrEnum):
    BINDING_SOURCE_BACKFILL = "backfill"
    BINDING_SOURCE_CUSTOMER = "customer"
    BINDING_SOURCE_SYSTEM = "system"

    def __str__(self) -> str:
        return str(self.value)
