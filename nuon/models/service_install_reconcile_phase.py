from enum import StrEnum


class ServiceInstallReconcilePhase(StrEnum):
    INSTALL_RECONCILE_PHASE_AWAITING_APPROVAL = "awaiting-approval"
    INSTALL_RECONCILE_PHASE_FAILED = "failed"
    INSTALL_RECONCILE_PHASE_NOT_APPLIED = "not-applied"
    INSTALL_RECONCILE_PHASE_PENDING = "pending"
    INSTALL_RECONCILE_PHASE_RECONCILED = "reconciled"
    INSTALL_RECONCILE_PHASE_RECONCILING = "reconciling"
    INSTALL_RECONCILE_PHASE_SKIPPED = "skipped"

    def __str__(self) -> str:
        return str(self.value)
