from __future__ import annotations
from datetime import datetime, timezone
from enum import IntEnum, StrEnum
from typing import Any
from pydantic import BaseModel, ConfigDict, Field

def utc_now() -> datetime:
    return datetime.now(timezone.utc)

class RiskLevel(IntEnum):
    LOW = 10
    MEDIUM = 20
    HIGH = 30
    CRITICAL = 40

class Decision(StrEnum):
    ALLOW = "allow"
    DENY = "deny"
    REQUIRE_APPROVAL = "require_approval"

class ConsentMode(StrEnum):
    NONE = "none"
    SESSION = "session"
    EXPLICIT = "explicit"

class WorkerStatus(StrEnum):
    IDLE = "idle"
    WORKING = "working"
    PAUSED = "paused"
    BLOCKED = "blocked"
    COMPLETED = "completed"
    FAILED = "failed"
    TERMINATED = "terminated"

class EventVisibility(StrEnum):
    USER = "user"
    OPERATOR = "operator"
    INTERNAL = "internal"
    AUDIT = "audit"

class EventKind(StrEnum):
    USER_MESSAGE = "user_message"
    AGENT_MESSAGE = "agent_message"
    REASONING = "reasoning"
    TOOL_REQUEST = "tool_request"
    TOOL_RESULT = "tool_result"
    CONTROL = "control"
    DELEGATION = "delegation"
    APPROVAL = "approval"
    EVIDENCE = "evidence"
    VERIFICATION = "verification"
    INTERNAL_DIAGNOSTIC = "internal_diagnostic"

class Capability(BaseModel):
    model_config = ConfigDict(frozen=True)
    name: str = Field(min_length=1)
    resource_scope: tuple[str, ...] = ()

class DigitalEmployeeDefinition(BaseModel):
    model_config = ConfigDict(frozen=True)
    employee_id: str = Field(min_length=1)
    role: str = Field(min_length=1)
    capabilities: tuple[Capability, ...]
    max_autonomous_risk: RiskLevel = RiskLevel.LOW

class ExecutionConsent(BaseModel):
    model_config = ConfigDict(frozen=True)
    mode: ConsentMode
    granted_by: str | None = None
    granted_at: datetime | None = None
    scope: tuple[str, ...] = ()

    @property
    def is_explicit(self) -> bool:
        return self.mode is ConsentMode.EXPLICIT and self.granted_by is not None

class ActionIntent(BaseModel):
    model_config = ConfigDict(frozen=True)
    action_id: str = Field(min_length=1)
    employee_id: str = Field(min_length=1)
    capability: str = Field(min_length=1)
    resource: str = Field(min_length=1)
    operation: str = Field(min_length=1)
    risk: RiskLevel
    arguments: dict[str, Any] = Field(default_factory=dict)
    consent: ExecutionConsent = Field(default_factory=lambda: ExecutionConsent(mode=ConsentMode.NONE))

class DecisionRecord(BaseModel):
    model_config = ConfigDict(frozen=True)
    action_id: str
    decision: Decision
    reason: str
    policy_snapshot: str
    decided_at: datetime = Field(default_factory=utc_now)
