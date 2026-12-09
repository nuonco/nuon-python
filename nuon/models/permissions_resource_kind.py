from enum import StrEnum


class PermissionsResourceKind(StrEnum):
    KIND_APP = "app"
    KIND_COMPONENT = "component"
    KIND_COMPONENT_BUILD = "component_build"
    KIND_COMPONENT_CONFIG = "component_config"
    KIND_EVENT = "event"
    KIND_EXECUTION_STATE = "execution_state"
    KIND_INSTALL = "install"
    KIND_LOG_STREAM = "log_stream"
    KIND_NOTIFICATION = "notification"
    KIND_OPERATION = "operation"
    KIND_ORG = "org"
    KIND_PHONE_HOME = "phone_home"
    KIND_RUNNER = "runner"
    KIND_RUNNER_JOB = "runner-job"
    KIND_STACK = "stack"
    KIND_TELEMETRY = "telemetry"
    KIND_WORKFLOW = "workflow"

    def __str__(self) -> str:
        return str(self.value)
