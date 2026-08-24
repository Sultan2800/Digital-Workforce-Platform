from __future__ import annotations
import hashlib
import json
from datetime import datetime
from typing import Any
from pydantic import BaseModel, ConfigDict, Field
from digital_workforce.types import utc_now

GENESIS_HASH = "0" * 64

class EvidenceEntry(BaseModel):
    model_config = ConfigDict(frozen=True)
    sequence: int
    event_type: str
    payload: dict[str, Any]
    previous_hash: str
    entry_hash: str
    created_at: datetime = Field(default_factory=utc_now)

def _canonical_bytes(*, sequence: int, event_type: str, payload: dict[str, Any], previous_hash: str) -> bytes:
    data = {"sequence": sequence, "event_type": event_type, "payload": payload, "previous_hash": previous_hash}
    return json.dumps(data, sort_keys=True, separators=(",", ":"), ensure_ascii=False, default=str).encode("utf-8")

class EvidenceChain:
    def __init__(self) -> None:
        self._entries: list[EvidenceEntry] = []

    @property
    def entries(self) -> tuple[EvidenceEntry, ...]:
        return tuple(self._entries)

    def append(self, event_type: str, payload: dict[str, Any]) -> EvidenceEntry:
        previous_hash = self._entries[-1].entry_hash if self._entries else GENESIS_HASH
        sequence = len(self._entries) + 1
        digest = hashlib.sha256(_canonical_bytes(sequence=sequence, event_type=event_type, payload=payload, previous_hash=previous_hash)).hexdigest()
        entry = EvidenceEntry(sequence=sequence, event_type=event_type, payload=payload, previous_hash=previous_hash, entry_hash=digest)
        self._entries.append(entry)
        return entry

    def verify(self) -> bool:
        previous_hash = GENESIS_HASH
        for expected_sequence, entry in enumerate(self._entries, start=1):
            if entry.sequence != expected_sequence or entry.previous_hash != previous_hash:
                return False
            expected_hash = hashlib.sha256(_canonical_bytes(sequence=entry.sequence, event_type=entry.event_type, payload=entry.payload, previous_hash=entry.previous_hash)).hexdigest()
            if entry.entry_hash != expected_hash:
                return False
            previous_hash = entry.entry_hash
        return True
