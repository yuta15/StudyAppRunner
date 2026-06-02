from dataclasses import dataclass, field
from typing import Self
from uuid import UUID, uuid4

from src.app.domain.models.runtime.value_object.resource_id import ResourceId, to_resource_id
from src.app.exceptions import DomainValidationError


@dataclass
class Runtime:
    runtime_id: UUID
    runtime_resource_id: ResourceId | None = None
    network_resource_ids: list[ResourceId] = field(default_factory=list)
    volume_resource_ids: list[ResourceId] = field(default_factory=list)

    def __setattr__(self, name: str, value: object) -> None:
        if name == "runtime_resource_id":
            value = self._to_runtime_resource_id(value)
        if name in ("network_resource_ids", "volume_resource_ids"):
            value = self._to_resource_ids(value)
        super().__setattr__(name, value)

    @classmethod
    def new(cls) -> Self:
        return Runtime(runtime_id=uuid4())

    def set_runtime_resource_id(self, runtime_resource_id: ResourceId | str) -> None:
        self.runtime_resource_id = runtime_resource_id

    @staticmethod
    def _to_runtime_resource_id(runtime_resource_id: object) -> ResourceId | None:
        if runtime_resource_id is None:
            return None
        return to_resource_id(runtime_resource_id)

    @staticmethod
    def _to_resource_ids(resource_ids: object) -> list[ResourceId]:
        if not isinstance(resource_ids, list):
            raise DomainValidationError("invalid resource ids")
        return [to_resource_id(resource_id) for resource_id in resource_ids]
