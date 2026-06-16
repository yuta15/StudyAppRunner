from dataclasses import dataclass
from typing import Self
from uuid import UUID, uuid4

from src.app.domain.models.runtime_definitions.entities.runtime_definition import RuntimeDefinition
from src.app.domain.models.runtime_definitions.value_objects import RuntimeNameVO
from src.app.domain.models.validater import validate_value_type


@dataclass(frozen=True)
class RuntimeEnvironmentDefinition:
    environment_definition_id: UUID
    environment_name: RuntimeNameVO
    runtime_definitions: tuple[RuntimeDefinition, ...]

    @classmethod
    def new(
        cls,
        environment_name: str,
        runtime_definitions: tuple[RuntimeDefinition, ...] | list[RuntimeDefinition],
    ) -> Self:
        return cls(
            environment_definition_id=uuid4(),
            environment_name=cls._to_runtime_name(value=environment_name),
            runtime_definitions=tuple(runtime_definitions),
        )

    def __post_init__(self) -> None:
        validate_value_type(value=self.environment_definition_id, type=UUID)
        validate_value_type(value=self.environment_name, type=RuntimeNameVO)
        self._validate_runtime_definitions(value=self.runtime_definitions)

    @staticmethod
    def _to_runtime_name(value: str) -> RuntimeNameVO:
        return RuntimeNameVO(value=value)

    @staticmethod
    def _validate_runtime_definitions(value: object) -> None:
        validate_value_type(value=value, type=tuple)
        if not value:
            raise ValueError("runtime_definitions must not be empty")
        for runtime_definition in value:
            validate_value_type(value=runtime_definition, type=RuntimeDefinition)
