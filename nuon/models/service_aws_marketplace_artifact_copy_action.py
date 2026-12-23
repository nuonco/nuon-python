from enum import StrEnum


class ServiceAWSMarketplaceArtifactCopyAction(StrEnum):
    COPIED = "copied"
    TAGGED = "tagged"
    UNCHANGED = "unchanged"

    def __str__(self) -> str:
        return str(self.value)
