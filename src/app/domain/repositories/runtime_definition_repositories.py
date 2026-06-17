from abc import ABC, abstractmethod
from uuid import UUID

from src.app.domain.models.runtime_definitions.entities.runtime_definition import RuntimeDefinition


class RuntimeDefinitionRepository(ABC):
    @abstractmethod
    def get(self, runtime_definition_id: UUID) -> RuntimeDefinition: ...

    @abstractmethod
    def list(self) -> list[RuntimeDefinition]: ...
