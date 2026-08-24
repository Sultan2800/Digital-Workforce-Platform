from __future__ import annotations
from pydantic import BaseModel, ConfigDict, Field

class ModelDescriptor(BaseModel):
    model_config = ConfigDict(frozen=True)
    model_id: str
    provider: str
    capabilities: frozenset[str]
    context_tokens: int = Field(gt=0)
    cost_rank: int = Field(ge=0)
    latency_rank: int = Field(ge=0)
    deployment_regions: frozenset[str] = frozenset()
    private_deployment: bool = False

class ModelRequirement(BaseModel):
    model_config = ConfigDict(frozen=True)
    required_capabilities: frozenset[str]
    min_context_tokens: int = Field(gt=0)
    deployment_region: str | None = None
    require_private: bool = False

class ModelCatalog:
    def __init__(self) -> None:
        self._models: dict[str, ModelDescriptor] = {}

    def register(self, descriptor: ModelDescriptor) -> None:
        self._models[descriptor.model_id] = descriptor

    def select(self, requirement: ModelRequirement) -> ModelDescriptor:
        eligible = [
            model for model in self._models.values()
            if requirement.required_capabilities.issubset(model.capabilities)
            and model.context_tokens >= requirement.min_context_tokens
            and (not requirement.require_private or model.private_deployment)
            and (requirement.deployment_region is None or requirement.deployment_region in model.deployment_regions)
        ]
        if not eligible:
            raise LookupError("no model satisfies the requirement")
        return min(eligible, key=lambda model: (model.cost_rank, model.latency_rank, model.model_id))
