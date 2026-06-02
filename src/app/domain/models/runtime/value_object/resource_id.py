from dataclasses import dataclass

from src.app.exceptions import DomainValidationError


@dataclass(frozen=True)
class ResourceId:
    value: str

    def __post_init__(self) -> None:
        if isinstance(self.value, str) and self.value.strip():
            return
        raise DomainValidationError("invalid resource id")


def to_resource_id(resource_id: object) -> ResourceId:
    if isinstance(resource_id, ResourceId):
        return resource_id
    if isinstance(resource_id, str):
        return ResourceId(resource_id)
    raise DomainValidationError("invalid resource id")
