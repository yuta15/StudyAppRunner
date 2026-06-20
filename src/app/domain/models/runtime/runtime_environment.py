from dataclasses import dataclass, field
from datetime import datetime, timezone
from typing import Self
from uuid import UUID, uuid4

from src.app.domain.models.runtime.enum import RuntimeEnvironmentStatus
from src.app.domain.models.runtime.runtime import Runtime
from src.app.domain.models.runtime_definitions.entities.runtime_environment_definition import RuntimeEnvironmentDefinition
from src.app.domain.models.validater import validate_optional_value_type, validate_value_type


@dataclass
class RuntimeEnvironment:
    runtime_environment_id: UUID
    runtime_environment_definition: RuntimeEnvironmentDefinition
    runtimes: tuple[Runtime, ...]
    runtime_environment_status: RuntimeEnvironmentStatus = RuntimeEnvironmentStatus.CREATING
    created_at: datetime = field(default_factory=lambda: datetime.now(tz=timezone.utc))
    removed_at: datetime | None = None
    expired_at: datetime | None = None

    @classmethod
    def new(cls, runtime_environment_definition: RuntimeEnvironmentDefinition) -> Self:
        return cls(
            runtime_environment_id=uuid4(),
            runtime_environment_definition=runtime_environment_definition,
            runtimes=tuple(
                Runtime.new(runtime_definition_id=runtime_definition.runtime_definition_id)
                for runtime_definition in runtime_environment_definition.runtime_definitions
            ),
            runtime_environment_status=RuntimeEnvironmentStatus.CREATING,
            created_at=datetime.now(tz=timezone.utc),
        )

    def __post_init__(self) -> None:
        validate_value_type(value=self.runtime_environment_id, type=UUID)
        validate_value_type(value=self.runtime_environment_definition, type=RuntimeEnvironmentDefinition)
        validate_value_type(value=self.runtimes, type=tuple)
        validate_value_type(value=self.runtime_environment_status, type=RuntimeEnvironmentStatus)
        validate_value_type(value=self.created_at, type=datetime)
        validate_optional_value_type(value=self.removed_at, type=datetime)
        validate_optional_value_type(value=self.expired_at, type=datetime)
        self._validate_runtimes()

    def to_running(self) -> None:
        if self._is_terminal_status():
            return
        self.runtime_environment_status = RuntimeEnvironmentStatus.RUNNING

    def to_failed(self) -> None:
        if self._is_terminal_status():
            return
        self.runtime_environment_status = RuntimeEnvironmentStatus.FAILED

    def to_removing(self) -> None:
        if self._is_terminal_status():
            return
        self.runtime_environment_status = RuntimeEnvironmentStatus.REMOVING

    def to_removed(self) -> None:
        if self.runtime_environment_status == RuntimeEnvironmentStatus.EXPIRED:
            return
        self.runtime_environment_status = RuntimeEnvironmentStatus.REMOVED
        if self.removed_at is None:
            self.removed_at = datetime.now(tz=timezone.utc)

    def to_expired(self) -> None:
        if self.runtime_environment_status == RuntimeEnvironmentStatus.REMOVED:
            return
        self.runtime_environment_status = RuntimeEnvironmentStatus.EXPIRED
        if self.expired_at is None:
            self.expired_at = datetime.now(tz=timezone.utc)

    def _validate_runtimes(self) -> None:
        if not self.runtimes:
            raise ValueError("runtimes must not be empty")
        for runtime in self.runtimes:
            validate_value_type(value=runtime, type=Runtime)

    def _is_terminal_status(self) -> bool:
        terminal_statuses = (
            RuntimeEnvironmentStatus.REMOVED,
            RuntimeEnvironmentStatus.EXPIRED,
        )
        return self.runtime_environment_status in terminal_statuses
