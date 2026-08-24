from __future__ import annotations
from pydantic import BaseModel, ConfigDict, Field, field_validator

class SecretReference(BaseModel):
    """Opaque pointer. Raw secret material must never be stored here."""
    model_config = ConfigDict(frozen=True)
    uri: str = Field(min_length=1)
    purpose: str = Field(min_length=1)

    @field_validator("uri")
    @classmethod
    def validate_uri(cls, value: str) -> str:
        if not value.startswith(("vault://", "secret://", "kms://")):
            raise ValueError("secret references must use vault://, secret:// or kms://")
        return value

    def audit_view(self) -> dict[str, str]:
        return {"secret_ref": self.uri, "purpose": self.purpose, "value": "<never-present>"}

SENSITIVE_KEYS = {"password","passwd","secret","token","api_key","apikey","authorization","credential"}

def redact_mapping(value: dict[str, object]) -> dict[str, object]:
    redacted: dict[str, object] = {}
    for key, item in value.items():
        if key.lower() in SENSITIVE_KEYS:
            redacted[key] = "<redacted>"
        elif isinstance(item, dict):
            redacted[key] = redact_mapping(item)
        else:
            redacted[key] = item
    return redacted
