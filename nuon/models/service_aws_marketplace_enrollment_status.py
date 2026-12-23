from enum import StrEnum


class ServiceAWSMarketplaceEnrollmentStatus(StrEnum):
    AWS_MARKETPLACE_ENROLLMENT_STATUS_ADDON_REQUIRED = "addon_required"
    AWS_MARKETPLACE_ENROLLMENT_STATUS_ENDED = "ended"
    AWS_MARKETPLACE_ENROLLMENT_STATUS_PENDING = "pending"
    AWS_MARKETPLACE_ENROLLMENT_STATUS_READY = "ready"
    AWS_MARKETPLACE_ENROLLMENT_STATUS_REGION_REQUIRED = "region_required"
    AWS_MARKETPLACE_ENROLLMENT_STATUS_SETUP_INCOMPLETE = "setup_incomplete"

    def __str__(self) -> str:
        return str(self.value)
