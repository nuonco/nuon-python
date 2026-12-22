from enum import StrEnum


class ServiceAWSMarketplaceLaunchStepStatus(StrEnum):
    AWS_MARKETPLACE_LAUNCH_STEP_STATUS_DONE = "done"
    AWS_MARKETPLACE_LAUNCH_STEP_STATUS_FAILED = "failed"
    AWS_MARKETPLACE_LAUNCH_STEP_STATUS_PENDING = "pending"

    def __str__(self) -> str:
        return str(self.value)
