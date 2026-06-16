from dataclasses import dataclass
from uuid import UUID

from src.app.domain.models.validater import (
    validate_int_value_range,
    validate_str_value_length,
    validate_value_type,
)

RESOURCE_DEFINITION_NAME_MIN_LENGTH = 1
RESOURCE_DEFINITION_NAME_MAX_LENGTH = 64
CPU_LIMIT_MILLI_MIN = 50
CPU_LIMIT_MILLI_MAX = 4000
MEMORY_LIMIT_MB_MIN = 64
MEMORY_LIMIT_MB_MAX = 8192


@dataclass(frozen=True)
class RuntimeResourceDefinition:
    runtime_resource_definition_id: UUID
    resource_definition_name: str
    cpu_limit_milli: int
    memory_limit_mb: int

    def __post_init__(self) -> None:
        validate_value_type(value=self.runtime_resource_definition_id, type=UUID)
        validate_str_value_length(
            value=self.resource_definition_name,
            min=RESOURCE_DEFINITION_NAME_MIN_LENGTH,
            max=RESOURCE_DEFINITION_NAME_MAX_LENGTH,
        )
        validate_int_value_range(
            value=self.cpu_limit_milli,
            min=CPU_LIMIT_MILLI_MIN,
            max=CPU_LIMIT_MILLI_MAX,
        )
        validate_int_value_range(
            value=self.memory_limit_mb,
            min=MEMORY_LIMIT_MB_MIN,
            max=MEMORY_LIMIT_MB_MAX,
        )
