from dataclasses import dataclass
from uuid import UUID

from src.app.exceptions import DomainValidationError


@dataclass(frozen=True)
class RuntimeImageDefinitions:
    image_id: UUID
    image_name: str

    def __post_init__(self) -> None:
        if not isinstance(self.image_id, UUID):
            raise DomainValidationError("invalid runtime image id")
        if not isinstance(self.image_name, str) or not self.image_name.strip():
            raise DomainValidationError("invalid runtime image name")
