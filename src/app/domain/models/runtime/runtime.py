from dataclasses import dataclass
from typing import Self
from uuid import UUID, uuid4

from src.app.domain.models.validater import validate_value_type


@dataclass
class Runtime:
    runtime_id: UUID
    runtime_definition_id: UUID

    @classmethod
    def new(cls, runtime_definition_id: UUID) -> Self:
        return cls(
            runtime_id=uuid4(),
            runtime_definition_id=runtime_definition_id,
        )

    def __post_init__(self) -> None:
        validate_value_type(value=self.runtime_id, type=UUID)
        validate_value_type(value=self.runtime_definition_id, type=UUID)
