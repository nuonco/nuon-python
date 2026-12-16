from enum import StrEnum


class AppManagedServiceAccountPurpose(StrEnum):
    MANAGED_SERVICE_ACCOUNT_PURPOSE_AWS_MARKETPLACE = "aws_marketplace"
    MANAGED_SERVICE_ACCOUNT_PURPOSE_LOG_STREAM = "log_stream"
    MANAGED_SERVICE_ACCOUNT_PURPOSE_PHONE_HOME = "phone_home"
    MANAGED_SERVICE_ACCOUNT_PURPOSE_RUNNER = "runner"
    MANAGED_SERVICE_ACCOUNT_PURPOSE_RUNNER_JOB = "runner_job"
    MANAGED_SERVICE_ACCOUNT_PURPOSE_STACK = "stack"
    MANAGED_SERVICE_ACCOUNT_PURPOSE_TELEMETRY_COLLECTOR = "telemetry_collector"

    def __str__(self) -> str:
        return str(self.value)
