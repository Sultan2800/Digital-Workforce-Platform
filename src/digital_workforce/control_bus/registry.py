from __future__ import annotations
from collections import deque
from dataclasses import dataclass, field
from datetime import datetime, timezone
from digital_workforce.types import WorkerStatus

@dataclass(slots=True)
class WorkerSession:
    session_id: str
    employee_id: str
    workspace_host: str
    status: WorkerStatus = WorkerStatus.IDLE
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    instruction_queue: deque[str] = field(default_factory=deque)

    def touch(self) -> None:
        self.updated_at = datetime.now(timezone.utc)

class DigitalLaborControlBus:
    """Process-local reference implementation of supervisor/session control."""
    def __init__(self) -> None:
        self._sessions: dict[str, WorkerSession] = {}

    def register(self, session: WorkerSession) -> None:
        if session.session_id in self._sessions:
            raise ValueError(f"session already registered: {session.session_id}")
        self._sessions[session.session_id] = session

    def list_workers(self) -> tuple[WorkerSession, ...]:
        return tuple(self._sessions.values())

    def get(self, session_id: str) -> WorkerSession:
        try:
            return self._sessions[session_id]
        except KeyError as exc:
            raise KeyError(f"unknown session: {session_id}") from exc

    def steer(self, session_id: str, instruction: str, *, force: bool = False) -> None:
        session = self.get(session_id)
        if session.status is WorkerStatus.TERMINATED:
            raise RuntimeError("cannot steer a terminated worker")
        (session.instruction_queue.appendleft if force else session.instruction_queue.append)(instruction)
        session.touch()

    def pause(self, session_id: str) -> None:
        session = self.get(session_id)
        session.status = WorkerStatus.PAUSED
        session.touch()

    def resume(self, session_id: str) -> None:
        session = self.get(session_id)
        if session.status is WorkerStatus.TERMINATED:
            raise RuntimeError("cannot resume a terminated worker")
        session.status = WorkerStatus.WORKING
        session.touch()

    def terminate(self, session_id: str) -> None:
        session = self.get(session_id)
        session.status = WorkerStatus.TERMINATED
        session.touch()
