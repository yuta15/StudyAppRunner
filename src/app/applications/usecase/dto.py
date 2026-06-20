from dataclasses import dataclass
from uuid import UUID


@dataclass(frozen=True)
class StartRuntimeResult:
    runtime_environment_id: UUID
    session_id: UUID


@dataclass(frozen=True)
class StopRuntimeResult:
    runtime_environment_id: UUID
    session_id: UUID
