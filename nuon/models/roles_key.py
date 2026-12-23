from enum import StrEnum


class RolesKey(StrEnum):
    APP_ADMIN = "app_admin"
    APP_EDITOR = "app_editor"
    APP_READER = "app_reader"
    INSTALL_ADMIN = "install_admin"
    INSTALL_EDITOR = "install_editor"
    INSTALL_READER = "install_reader"
    JOB_INSTALL = "job_install"
    JOB_RUNNER = "job_runner"
    LOG_STREAM = "log_stream"
    MARKETPLACE_SIGNUP = "marketplace_signup"
    ORG_ADMIN = "org_admin"
    ORG_EDITOR = "org_editor"
    ORG_READER = "org_reader"
    PHONE_HOME = "phone_home"
    RUNNER = "runner"
    RUNNER_INSTALL = "runner_install"
    RUNNER_JOB = "runner_job"
    STACK = "stack"
    TELEMETRY_COLLECTOR = "telemetry_collector"

    def __str__(self) -> str:
        return str(self.value)
