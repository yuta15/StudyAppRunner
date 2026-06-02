from uuid import UUID

from sqlmodel import Session as DBSession

from src.app.applications.usecase.dependencies import RemoveRuntimeDependencies
from src.app.applications.usecase.dto import RemoveRuntimeResponse
from src.app.domain.models import ResourceId, Runtime
from src.app.exceptions import DomainValidationError


class RemoveRuntime:
    def __init__(self, session: DBSession, dependencies: RemoveRuntimeDependencies):
        self._dependencies = dependencies
        self._session = session

    def exec(self, runtime_id: UUID) -> RemoveRuntimeResponse:
        runtime = self._dependencies.runtime_repository.get(runtime_id=runtime_id)
        runtime_resource_id = self._runtime_resource_id(runtime=runtime)

        self._dependencies.runtime_adapter.remove_runtime(runtime_resource_id=runtime_resource_id)

        return RemoveRuntimeResponse(runtime_id=runtime.runtime_id)

    def _runtime_resource_id(self, runtime: Runtime) -> ResourceId:
        if runtime.runtime_resource_id is None:
            raise DomainValidationError("runtime resource id is not set")
        return runtime.runtime_resource_id
