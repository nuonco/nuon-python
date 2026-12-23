from enum import StrEnum


class PermissionsBundleID(StrEnum):
    APP_ADMIN = "app:admin"
    APP_DEFINITION_READ = "app_definition:read"
    APP_DEFINITION_WRITE = "app_definition:write"
    APP_EDITOR = "app:editor"
    APP_MARKETPLACE_SIGNUP = "app:marketplace_signup"
    APP_READ = "app:read"
    COLLECTOR_PROTOCOL = "collector:protocol"
    INSTALL_ADMIN = "install:admin"
    INSTALL_EDITOR = "install:editor"
    INSTALL_READ = "install:read"
    INSTALL_WRITE = "install:write"
    JOB_INSTALL_PROTOCOL = "job_install:protocol"
    JOB_RUNNER_PROTOCOL = "job_runner:protocol"
    LOG_WRITER_PROTOCOL = "log_writer:protocol"
    ORG_ACCESS_READ = "org_access:read"
    ORG_EDIT = "org:edit"
    ORG_READ = "org:read"
    ORG_READER_COMPATIBILITY = "org_reader:compatibility"
    ORG_WRITE = "org:write"
    PHONE_HOME_PROTOCOL = "phone_home:protocol"
    RUNNER_INSTALL_PROTOCOL = "runner_install:protocol"
    RUNNER_JOB_PROTOCOL = "runner_job:protocol"
    RUNNER_JOB_READ = "runner_job:read"
    RUNNER_PROTOCOL = "runner:protocol"
    STACK_PROTOCOL = "stack:protocol"

    def __str__(self) -> str:
        return str(self.value)
