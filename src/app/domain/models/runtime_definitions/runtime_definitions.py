from dataclasses import dataclass
from uuid import UUID

from src.app.domain.models.runtime_definitions.runtime_image_definitions import RuntimeImageDefinitions
from src.app.domain.models.runtime_definitions.runtime_spec_definitions import RuntimeSpecDefinitions
from src.app.exceptions import DomainValidationError


@dataclass(frozen=True)
class RuntimeDefinitions:
    definition_id: UUID
    image: RuntimeImageDefinitions
    spec: RuntimeSpecDefinitions

    def __post_init__(self) -> None:
        if not isinstance(self.definition_id, UUID):
            raise DomainValidationError("invalid runtime definition id")
        if not isinstance(self.image, RuntimeImageDefinitions):
            raise DomainValidationError("invalid runtime image definitions")
        if not isinstance(self.spec, RuntimeSpecDefinitions):
            raise DomainValidationError("invalid runtime spec definitions")
