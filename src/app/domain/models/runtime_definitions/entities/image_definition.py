from dataclasses import dataclass
from uuid import UUID

from src.app.domain.models.validater import validate_str_value_length, validate_value_type


@dataclass(frozen=True)
class ImageDefinition:
    image_definition_id: UUID
    image_name: str
    image_version: str
    command: tuple[str, ...]
    args: tuple[str, ...]

    def __post_init__(self) -> None:
        image_name_min_length = 1
        image_name_max_length = 255
        image_version_min_length = 1
        image_version_max_length = 128

        validate_value_type(value=self.image_definition_id, type=UUID)
        validate_str_value_length(
            value=self.image_name,
            min=image_name_min_length,
            max=image_name_max_length,
        )
        validate_str_value_length(
            value=self.image_version,
            min=image_version_min_length,
            max=image_version_max_length,
        )
        self._validate_str_tuple(value=self.command)
        self._validate_str_tuple(value=self.args)

    @staticmethod
    def _validate_str_tuple(value: object) -> None:
        validate_value_type(value=value, type=tuple)
        for item in value:
            validate_value_type(value=item, type=str)
