from datetime import datetime, timedelta, timezone
import pytest
from digital_workforce.assurance.kernel import AssuranceKernel, AssurancePolicy
from digital_workforce.control_bus.registry import DigitalLaborControlBus, WorkerSession
from digital_workforce.delegation.service import DelegationGrant, ensure_child_grant_is_subset
from digital_workforce.evidence.store import EvidenceChain
from digital_workforce.events.bus import AgentEvent
from digital_workforce.model_gateway.catalog import ModelCatalog, ModelDescriptor, ModelRequirement
from digital_workforce.security.secrets import SecretReference, redact_mapping
from digital_workforce.types import ActionIntent, Capability, ConsentMode, Decision, DigitalEmployeeDefinition, EventKind, EventVisibility, ExecutionConsent, RiskLevel, WorkerStatus

def test_assurance_requires_approval_above_authority():
    employee = DigitalEmployeeDefinition(employee_id="employee-1", role="techops", capabilities=(Capability(name="ticket.update"),), max_autonomous_risk=RiskLevel.LOW)
    intent = ActionIntent(action_id="a-1", employee_id="employee-1", capability="ticket.update", resource="incident-42", operation="close", risk=RiskLevel.MEDIUM)
    result = AssuranceKernel(AssurancePolicy(snapshot_id="policy-v1", approval_at_or_above=RiskLevel.MEDIUM)).evaluate(employee=employee, intent=intent)
    assert result.decision is Decision.REQUIRE_APPROVAL

def test_assurance_allows_explicitly_consented_action_within_authority():
    employee = DigitalEmployeeDefinition(employee_id="employee-1", role="techops", capabilities=(Capability(name="ticket.update"),), max_autonomous_risk=RiskLevel.MEDIUM)
    intent = ActionIntent(action_id="a-2", employee_id="employee-1", capability="ticket.update", resource="incident-42", operation="close", risk=RiskLevel.MEDIUM, consent=ExecutionConsent(mode=ConsentMode.EXPLICIT, granted_by="operator-1", granted_at=datetime.now(timezone.utc), scope=("incident-42",)))
    result = AssuranceKernel(AssurancePolicy(snapshot_id="policy-v1", approval_at_or_above=RiskLevel.MEDIUM)).evaluate(employee=employee, intent=intent)
    assert result.decision is Decision.ALLOW

def test_delegation_cannot_expand_parent_authority():
    now = datetime.now(timezone.utc)
    parent = DelegationGrant(issuer_agent="supervisor", target_agent="worker-a", parent_task="task-1", capabilities=frozenset({"email.read"}), resources=frozenset({"inbox"}), max_risk=RiskLevel.LOW, policy_snapshot="p1", expires_at=now + timedelta(hours=1))
    child = DelegationGrant(issuer_agent="worker-a", target_agent="worker-b", parent_task="task-1", capabilities=frozenset({"email.read", "email.send"}), resources=frozenset({"inbox"}), max_risk=RiskLevel.LOW, policy_snapshot="p1", expires_at=now + timedelta(minutes=30))
    with pytest.raises(ValueError, match="cannot add capabilities"):
        ensure_child_grant_is_subset(parent, child)

def test_internal_event_cannot_render_to_user():
    event = AgentEvent(event_id="e-1", session_id="s-1", kind=EventKind.INTERNAL_DIAGNOSTIC, visibility=EventVisibility.INTERNAL, payload={"detail": "internal routing state"})
    with pytest.raises(PermissionError):
        event.user_view()

def test_secret_reference_contains_no_secret_value():
    ref = SecretReference(uri="vault://tenant-1/sap/prod", purpose="sap-auth")
    serialized = ref.model_dump_json()
    assert "password" not in serialized.lower()
    assert "token" not in serialized.lower()
    assert ref.audit_view()["value"] == "<never-present>"

def test_redaction_is_recursive():
    value = {"username": "svc", "password": "do-not-log", "nested": {"api_key": "do-not-log-either"}}
    assert redact_mapping(value) == {"username": "svc", "password": "<redacted>", "nested": {"api_key": "<redacted>"}}

def test_control_bus_queues_and_interrupts():
    bus = DigitalLaborControlBus()
    bus.register(WorkerSession(session_id="s-1", employee_id="techops", workspace_host="host-1", status=WorkerStatus.WORKING))
    bus.steer("s-1", "normal instruction")
    bus.steer("s-1", "urgent instruction", force=True)
    session = bus.get("s-1")
    assert list(session.instruction_queue) == ["urgent instruction", "normal instruction"]
    bus.pause("s-1")
    assert session.status is WorkerStatus.PAUSED

def test_model_catalog_is_capability_based():
    catalog = ModelCatalog()
    catalog.register(ModelDescriptor(model_id="fast-public", provider="provider-a", capabilities=frozenset({"tools", "text"}), context_tokens=128000, cost_rank=1, latency_rank=1, deployment_regions=frozenset({"global"})))
    catalog.register(ModelDescriptor(model_id="private-reasoner", provider="provider-b", capabilities=frozenset({"tools", "text", "reasoning"}), context_tokens=256000, cost_rank=5, latency_rank=3, deployment_regions=frozenset({"sa"}), private_deployment=True))
    selected = catalog.select(ModelRequirement(required_capabilities=frozenset({"reasoning", "tools"}), min_context_tokens=200000, deployment_region="sa", require_private=True))
    assert selected.model_id == "private-reasoner"

def test_evidence_chain_detects_tampering():
    chain = EvidenceChain()
    chain.append("action.requested", {"action_id": "a-1"})
    chain.append("action.executed", {"action_id": "a-1", "success": True})
    assert chain.verify() is True
    second = chain._entries[1]
    chain._entries[1] = second.model_copy(update={"payload": {"success": False}})
    assert chain.verify() is False
