from __future__ import annotations
from enum import StrEnum
from pydantic import BaseModel, ConfigDict, Field
from digital_workforce.security.secrets import SecretReference

class WorkspaceTargetKind(StrEnum):
    LOCAL_DESKTOP = "local_desktop"
    CUSTOMER_VM = "customer_vm"
    DOCKER = "docker"
    KUBERNETES = "kubernetes"
    PRIVATE_CLOUD = "private_cloud"
    CUSTOMER_DATACENTER = "customer_datacenter"

class WorkspaceTarget(BaseModel):
    model_config = ConfigDict(frozen=True)
    target_id: str
    kind: WorkspaceTargetKind
    region: str | None = None
    customer_hosted: bool = False

class ExecutionRequest(BaseModel):
    model_config = ConfigDict(frozen=True)
    action_id: str
    tool: str
    operation: str
    arguments: dict[str, object] = Field(default_factory=dict)
    secret_refs: tuple[SecretReference, ...] = ()
    target: WorkspaceTarget

class ExecutionResult(BaseModel):
    model_config = ConfigDict(frozen=True)
    action_id: str
    success: bool
    result_ref: str | None = None
    verification_ref: str | None = None
    error_code: str | None = None
