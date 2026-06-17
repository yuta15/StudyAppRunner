from dataclasses import dataclass
from uuid import UUID

from src.app.domain.models.validater import (
    validate_int_value_range,
    validate_str_value_length,
    validate_value_type,
)


@dataclass(frozen=True)
class RuntimeResourceDefinition:
    runtime_resource_definition_id: UUID
    resource_definition_name: str
    cpu_limit_milli: int
    memory_limit_mb: int

    def __post_init__(self) -> None:
        resource_definition_name_min_length = 1
        resource_definition_name_max_length = 64
        cpu_limit_milli_min = 50
        cpu_limit_milli_max = 4000
        memory_limit_mb_min = 64
        memory_limit_mb_max = 8192

        validate_value_type(value=self.runtime_resource_definition_id, type=UUID)
        validate_str_value_length(
            value=self.resource_definition_name,
            min=resource_definition_name_min_length,
            max=resource_definition_name_max_length,
        )
        validate_int_value_range(
            value=self.cpu_limit_milli,
            min=cpu_limit_milli_min,
            max=cpu_limit_milli_max,
        )
        validate_int_value_range(
            value=self.memory_limit_mb,
            min=memory_limit_mb_min,
            max=memory_limit_mb_max,
        )
