from abc import ABC, abstractmethod
from uuid import UUID

from src.app.domain.models.runtime import RuntimeEnvironment, RuntimeEnvironmentStatus


class RuntimeEnvironmentRepository(ABC):
    @abstractmethod
    def save(self, runtime_environment: RuntimeEnvironment) -> None: ...

    @abstractmethod
    def get(self, runtime_environment_id: UUID) -> RuntimeEnvironment: ...

    @abstractmethod
    def list_by_status(self, runtime_environment_status: RuntimeEnvironmentStatus) -> list[RuntimeEnvironment]: ...
