from __future__ import annotations
from datetime import datetime, timezone
from uuid import uuid4
from pydantic import BaseModel, ConfigDict, Field
from digital_workforce.types import RiskLevel

class DelegationGrant(BaseModel):
    model_config = ConfigDict(frozen=True)
    grant_id: str = Field(default_factory=lambda: str(uuid4()))
    issuer_agent: str
    target_agent: str
    parent_task: str
    capabilities: frozenset[str]
    resources: frozenset[str]
    max_risk: RiskLevel
    policy_snapshot: str
    expires_at: datetime
    nonce: str = Field(default_factory=lambda: str(uuid4()))

    def is_valid_for(self, *, capability: str, resource: str, risk: RiskLevel, now: datetime | None = None) -> bool:
        current = now or datetime.now(timezone.utc)
        return (
            current < self.expires_at
            and capability in self.capabilities
            and (resource in self.resources or "*" in self.resources)
            and risk <= self.max_risk
        )

def ensure_child_grant_is_subset(parent: DelegationGrant, child: DelegationGrant) -> None:
    if not child.capabilities.issubset(parent.capabilities):
        raise ValueError("child grant cannot add capabilities")
    if "*" not in parent.resources and not child.resources.issubset(parent.resources):
        raise ValueError("child grant cannot expand resource scope")
    if child.max_risk > parent.max_risk:
        raise ValueError("child grant cannot increase risk authority")
    if child.expires_at > parent.expires_at:
        raise ValueError("child grant cannot outlive parent grant")
