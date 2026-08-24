from __future__ import annotations
from collections import defaultdict
from collections.abc import Callable
from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from digital_workforce.types import EventKind, EventVisibility, utc_now

class AgentEvent(BaseModel):
    model_config = ConfigDict(frozen=True)
    event_id: str
    session_id: str
    kind: EventKind
    visibility: EventVisibility
    payload: dict[str, object] = Field(default_factory=dict)
    created_at: datetime = Field(default_factory=utc_now)

    def user_view(self) -> "AgentEvent":
        if self.visibility is EventVisibility.INTERNAL:
            raise PermissionError("internal events cannot be rendered to the user")
        if self.kind is EventKind.INTERNAL_DIAGNOSTIC:
            raise PermissionError("internal diagnostics cannot become user messages")
        return self

EventHandler = Callable[[AgentEvent], None]

class TypedEventBus:
    def __init__(self) -> None:
        self._handlers: dict[EventKind, list[EventHandler]] = defaultdict(list)

    def subscribe(self, kind: EventKind, handler: EventHandler) -> None:
        self._handlers[kind].append(handler)

    def publish(self, event: AgentEvent) -> None:
        for handler in tuple(self._handlers[event.kind]):
            handler(event)
