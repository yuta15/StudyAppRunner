from collections.abc import Callable
from contextlib import nullcontext
from uuid import UUID

import pytest

from src.app.domain.models.runtime import ResourceId, Runtime
from src.tests.unit.applications.usecase.parameters import (
    DEFAULT_RUNTIME_ID,
    DEFAULT_RUNTIME_RESOURCE_ID,
)


class DBSessionStub:
    def begin(self) -> nullcontext[None]:
        return nullcontext()


@pytest.fixture
def db_session_stub() -> DBSessionStub:
    return DBSessionStub()


@pytest.fixture
def runtime_resource_id() -> ResourceId:
    return ResourceId(DEFAULT_RUNTIME_RESOURCE_ID)


@pytest.fixture
def runtime_factory() -> Callable[..., Runtime]:
    def _factory(
        *,
        runtime_id: UUID = DEFAULT_RUNTIME_ID,
        runtime_resource_id: ResourceId | None = None,
    ) -> Runtime:
        return Runtime(
            runtime_id=runtime_id,
            runtime_resource_id=runtime_resource_id,
        )

    return _factory
