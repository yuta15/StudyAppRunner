from dataclasses import dataclass
from uuid import UUID

from src.app.domain.models.validater import validate_str_value_length, validate_value_type

IMAGE_NAME_MIN_LENGTH = 1
IMAGE_NAME_MAX_LENGTH = 255
IMAGE_VERSION_MIN_LENGTH = 1
IMAGE_VERSION_MAX_LENGTH = 128


@dataclass(frozen=True)
class ImageDefinition:
    image_definition_id: UUID
    image_name: str
    image_version: str
    command: tuple[str, ...]
    args: tuple[str, ...]

    def __post_init__(self) -> None:
        validate_value_type(value=self.image_definition_id, type=UUID)
        validate_str_value_length(
            value=self.image_name,
            min=IMAGE_NAME_MIN_LENGTH,
            max=IMAGE_NAME_MAX_LENGTH,
        )
        validate_str_value_length(
            value=self.image_version,
            min=IMAGE_VERSION_MIN_LENGTH,
            max=IMAGE_VERSION_MAX_LENGTH,
        )
        self._validate_str_tuple(value=self.command)
        self._validate_str_tuple(value=self.args)

    @staticmethod
    def _validate_str_tuple(value: object) -> None:
        validate_value_type(value=value, type=tuple)
        for item in value:
            validate_value_type(value=item, type=str)
