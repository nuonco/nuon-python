from enum import StrEnum


class ServiceAWSMarketplaceImageTargetKind(StrEnum):
    ARTIFACT = "artifact"
    IMAGE = "image"

    def __str__(self) -> str:
        return str(self.value)
