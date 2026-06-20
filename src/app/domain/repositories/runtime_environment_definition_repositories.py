from abc import ABC, abstractmethod
from uuid import UUID

from src.app.domain.models.runtime_definitions import RuntimeEnvironmentDefinition, RuntimeNameVO


class RuntimeEnvironmentDefinitionRepository(ABC):
    @abstractmethod
    def get(self, runtime_environment_definition_id: UUID) -> RuntimeEnvironmentDefinition: ...

    @abstractmethod
    def get_by_name(self, environment_name: RuntimeNameVO) -> RuntimeEnvironmentDefinition: ...
