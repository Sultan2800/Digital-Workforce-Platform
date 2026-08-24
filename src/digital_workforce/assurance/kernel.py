from __future__ import annotations
from dataclasses import dataclass
from digital_workforce.delegation.service import DelegationGrant
from digital_workforce.types import ActionIntent, Decision, DecisionRecord, DigitalEmployeeDefinition, RiskLevel

@dataclass(frozen=True, slots=True)
class AssurancePolicy:
    snapshot_id: str
    approval_at_or_above: RiskLevel = RiskLevel.MEDIUM
    prohibited_capabilities: frozenset[str] = frozenset()

class AssuranceKernel:
    """Deterministic gate before any external side effect."""
    def __init__(self, policy: AssurancePolicy) -> None:
        self._policy = policy

    def evaluate(self, *, employee: DigitalEmployeeDefinition, intent: ActionIntent, delegation: DelegationGrant | None = None) -> DecisionRecord:
        capabilities = {cap.name for cap in employee.capabilities}
        if intent.employee_id != employee.employee_id:
            return self._deny(intent, "employee identity mismatch")
        if intent.capability not in capabilities:
            return self._deny(intent, "employee lacks required capability")
        if intent.capability in self._policy.prohibited_capabilities:
            return self._deny(intent, "capability prohibited by policy")
        if delegation is not None and not delegation.is_valid_for(capability=intent.capability, resource=intent.resource, risk=intent.risk):
            return self._deny(intent, "delegation grant does not authorize action")
        if intent.risk > employee.max_autonomous_risk:
            return self._approval(intent, "risk exceeds employee autonomous authority")
        if intent.risk >= self._policy.approval_at_or_above and not intent.consent.is_explicit:
            return self._approval(intent, "policy requires explicit execution consent")
        return DecisionRecord(action_id=intent.action_id, decision=Decision.ALLOW, reason="authorized by capability, policy, risk and consent", policy_snapshot=self._policy.snapshot_id)

    def _deny(self, intent: ActionIntent, reason: str) -> DecisionRecord:
        return DecisionRecord(action_id=intent.action_id, decision=Decision.DENY, reason=reason, policy_snapshot=self._policy.snapshot_id)

    def _approval(self, intent: ActionIntent, reason: str) -> DecisionRecord:
        return DecisionRecord(action_id=intent.action_id, decision=Decision.REQUIRE_APPROVAL, reason=reason, policy_snapshot=self._policy.snapshot_id)
