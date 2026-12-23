from enum import StrEnum


class ServiceAWSMarketplaceLaunchStatus(StrEnum):
    AWS_MARKETPLACE_LAUNCH_STATUS_DEPLOYING = "deploying"
    AWS_MARKETPLACE_LAUNCH_STATUS_ENDED = "ended"
    AWS_MARKETPLACE_LAUNCH_STATUS_FAILED = "failed"
    AWS_MARKETPLACE_LAUNCH_STATUS_INPUTS_REQUIRED = "inputs_required"
    AWS_MARKETPLACE_LAUNCH_STATUS_INSTALL_NOT_FOUND = "install_not_found"
    AWS_MARKETPLACE_LAUNCH_STATUS_READY = "ready"
    AWS_MARKETPLACE_LAUNCH_STATUS_STACK_PENDING = "stack_pending"

    def __str__(self) -> str:
        return str(self.value)
