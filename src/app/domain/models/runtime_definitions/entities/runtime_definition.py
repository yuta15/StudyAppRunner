from dataclasses import dataclass
from typing import Self
from uuid import UUID, uuid4

from src.app.domain.models.runtime_definitions.entities.access_definitions import AccessDefinition
from src.app.domain.models.runtime_definitions.entities.image_definition import ImageDefinition
from src.app.domain.models.runtime_definitions.entities.runtime_resource_definition import RuntimeResourceDefinition
from src.app.domain.models.runtime_definitions.value_objects import RuntimeNameVO
from src.app.domain.models.validater import validate_value_type


@dataclass(frozen=True)
class RuntimeDefinition:
    runtime_definition_id: UUID
    runtime_definition_name: RuntimeNameVO
    runtime_image_definition: ImageDefinition
    runtime_resource_definition: RuntimeResourceDefinition
    access_definitions: tuple[AccessDefinition, ...]

    @classmethod
    def new(
        cls,
        runtime_name: str,
        image_definition: ImageDefinition,
        resource_definition: RuntimeResourceDefinition,
        access_definitions: tuple[AccessDefinition, ...],
    ) -> Self:
        return cls(
            runtime_definition_id=uuid4(),
            runtime_definition_name=RuntimeNameVO(value=runtime_name),
            runtime_image_definition=image_definition,
            runtime_resource_definition=resource_definition,
            access_definitions=access_definitions,
        )

    def __post_init__(self) -> None:
        validate_value_type(value=self.runtime_definition_id, type=UUID)
        validate_value_type(value=self.runtime_definition_name, type=RuntimeNameVO)
        validate_value_type(value=self.runtime_image_definition, type=ImageDefinition)
        validate_value_type(value=self.runtime_resource_definition, type=RuntimeResourceDefinition)
        self._validate_access_definitions(value=self.access_definitions)

    @staticmethod
    def _validate_access_definitions(value: object) -> None:
        validate_value_type(value=value, type=tuple)
        if not value:
            raise ValueError("access_definitions must not be empty")
        for access_definition in value:
            validate_value_type(value=access_definition, type=AccessDefinition)
