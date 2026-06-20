from dataclasses import dataclass
from uuid import UUID

from src.app.domain.models.validater import (
    validate_int_value_range,
    validate_str_value_length,
    validate_value_type,
)


@dataclass(frozen=True)
class AccessDefinition:
    access_definition_id: UUID
    access_name: str

    def __post_init__(self) -> None:
        access_name_min_length = 1
        access_name_max_length = 64

        validate_value_type(value=self.access_definition_id, type=UUID)
        validate_str_value_length(
            value=self.access_name,
            min=access_name_min_length,
            max=access_name_max_length,
        )


@dataclass(frozen=True)
class TTYAccessDefinition(AccessDefinition):
    shell: tuple[str, ...]

    def __post_init__(self) -> None:
        super().__post_init__()
        self._validate_shell(value=self.shell)

    @staticmethod
    def _validate_shell(value: object) -> None:
        shell_command_min_length = 1
        shell_command_max_length = 255

        validate_value_type(value=value, type=tuple)
        if not value:
            raise ValueError("shell must not be empty")
        for item in value:
            validate_str_value_length(
                value=item,
                min=shell_command_min_length,
                max=shell_command_max_length,
            )


@dataclass(frozen=True)
class HTTPAccessDefinition(AccessDefinition):
    listen_port: int
    path: str = "/"

    def __post_init__(self) -> None:
        http_listen_port_min = 1
        http_listen_port_max = 65535
        http_path_min_length = 1
        http_path_max_length = 2048

        super().__post_init__()
        validate_int_value_range(
            value=self.listen_port,
            min=http_listen_port_min,
            max=http_listen_port_max,
        )
        validate_str_value_length(
            value=self.path,
            min=http_path_min_length,
            max=http_path_max_length,
        )
        if not self.path.startswith("/"):
            raise ValueError("path must start with /")
