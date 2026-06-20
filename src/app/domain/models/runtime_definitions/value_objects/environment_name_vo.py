from dataclasses import dataclass

from src.app.domain.models.validater import validate_value_type, validate_str_value_length


@dataclass(frozen=True)
class RuntimeNameVO:
    value:str

    def __post_init__(self):
        validate_value_type(value=self.value, type=str)
        validate_str_value_length(value=self.value, min=3, max=24)