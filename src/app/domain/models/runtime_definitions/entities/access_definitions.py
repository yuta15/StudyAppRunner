from dataclasses import dataclass
from uuid import UUID

from src.app.domain.models.validater import (
    validate_int_value_range,
    validate_str_value_length,
    validate_value_type,
)

ACCESS_NAME_MIN_LENGTH = 1
ACCESS_NAME_MAX_LENGTH = 64
SHELL_COMMAND_MIN_LENGTH = 1
SHELL_COMMAND_MAX_LENGTH = 255
HTTP_LISTEN_PORT_MIN = 1
HTTP_LISTEN_PORT_MAX = 65535
HTTP_PATH_MIN_LENGTH = 1
HTTP_PATH_MAX_LENGTH = 2048


@dataclass(frozen=True)
class AccessDefinition:
    access_definition_id: UUID
    access_name: str

    def __post_init__(self) -> None:
        validate_value_type(value=self.access_definition_id, type=UUID)
        validate_str_value_length(
            value=self.access_name,
            min=ACCESS_NAME_MIN_LENGTH,
            max=ACCESS_NAME_MAX_LENGTH,
        )


@dataclass(frozen=True)
class TTYAccessDefinition(AccessDefinition):
    shell: tuple[str, ...]

    def __post_init__(self) -> None:
        super().__post_init__()
        self._validate_shell(value=self.shell)

    @staticmethod
    def _validate_shell(value: object) -> None:
        validate_value_type(value=value, type=tuple)
        if not value:
            raise ValueError("shell must not be empty")
        for item in value:
            validate_str_value_length(
                value=item,
                min=SHELL_COMMAND_MIN_LENGTH,
                max=SHELL_COMMAND_MAX_LENGTH,
            )


@dataclass(frozen=True)
class HTTPAccessDefinition(AccessDefinition):
    listen_port: int
    path: str = "/"

    def __post_init__(self) -> None:
        super().__post_init__()
        validate_int_value_range(
            value=self.listen_port,
            min=HTTP_LISTEN_PORT_MIN,
            max=HTTP_LISTEN_PORT_MAX,
        )
        validate_str_value_length(
            value=self.path,
            min=HTTP_PATH_MIN_LENGTH,
            max=HTTP_PATH_MAX_LENGTH,
        )
        if not self.path.startswith("/"):
            raise ValueError("path must start with /")
