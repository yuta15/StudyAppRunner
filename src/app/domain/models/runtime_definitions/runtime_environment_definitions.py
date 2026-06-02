from dataclasses import dataclass
from uuid import UUID

from src.app.domain.models.runtime_definitions.runtime_definitions import RuntimeDefinitions
from src.app.exceptions import DomainValidationError


@dataclass(frozen=True)
class RuntimeEnvironmentDefinitions:
    environment_id: UUID
    runtime_definitions: list[RuntimeDefinitions]

    def __post_init__(self) -> None:
        if not isinstance(self.environment_id, UUID):
            raise DomainValidationError("invalid runtime environment id")
        if not self._has_runtime_definitions(self.runtime_definitions):
            raise DomainValidationError("invalid runtime definitions")

    @staticmethod
    def _has_runtime_definitions(runtime_definitions: object) -> bool:
        if not isinstance(runtime_definitions, list) or not runtime_definitions:
            return False
        return all(isinstance(runtime_definition, RuntimeDefinitions) for runtime_definition in runtime_definitions)
