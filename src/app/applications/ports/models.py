from enum import Enum
from uuid import UUID
from dataclasses import dataclass

from src.app.domain.models.runtime import ResourceId


class RuntimeResourceStatus(Enum):
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"
    NOT_FOUND = "NOT_FOUND"


@dataclass(frozen=True)
class RuntimeResourceBinding:
    runtime_definition_id: UUID
    runtime_resource_id: ResourceId
    network_resource_ids: list[ResourceId]
    volume_resource_ids: list[ResourceId]


@dataclass(frozen=True)
class RuntimeEnvironmentResources:
    environment_id: UUID
    runtimes: list[RuntimeResourceBinding]
    shared_network_resource_ids: list[ResourceId]
    shared_volume_resource_ids: list[ResourceId]


@dataclass(frozen=True)
class RuntimeResourceStatusSet:
    runtime_resource_id: ResourceId
    status: RuntimeResourceStatus
