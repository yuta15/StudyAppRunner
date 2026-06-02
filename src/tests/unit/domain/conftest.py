from collections.abc import Callable
from datetime import datetime, timezone
from uuid import UUID

import pytest

from src.app.domain.models.runtime import (
    ResourceId,
    Runtime,
)
from src.app.domain.models.runtime_definitions import (
    RuntimeDefinitions,
    RuntimeImageDefinitions,
    RuntimeSpecDefinitions,
)
from src.app.domain.models.session import Session, SessionStatus
from src.tests.unit.domain.parameters import (
    DEFAULT_RUNTIME_CPU_LIMIT,
    DEFAULT_RUNTIME_DEFINITION_ID,
    DEFAULT_RUNTIME_ID,
    DEFAULT_RUNTIME_IMAGE_ID,
    DEFAULT_RUNTIME_IMAGE_NAME,
    DEFAULT_RUNTIME_MEMORY_LIMIT_MB,
    DEFAULT_RUNTIME_RESOURCE_ID,
    DEFAULT_SESSION_ID,
    DEFAULT_SESSION_RUNTIME_ID,
)


@pytest.fixture
def runtime_resource_id_value() -> str:
    return DEFAULT_RUNTIME_RESOURCE_ID


@pytest.fixture
def runtime_resource_id(runtime_resource_id_value: str) -> ResourceId:
    return ResourceId(runtime_resource_id_value)


@pytest.fixture
def runtime_image_definitions() -> RuntimeImageDefinitions:
    return RuntimeImageDefinitions(
        image_id=DEFAULT_RUNTIME_IMAGE_ID,
        image_name=DEFAULT_RUNTIME_IMAGE_NAME,
    )


@pytest.fixture
def runtime_spec_definitions() -> RuntimeSpecDefinitions:
    return RuntimeSpecDefinitions(
        cpu_limit=DEFAULT_RUNTIME_CPU_LIMIT,
        memory_limit_mb=DEFAULT_RUNTIME_MEMORY_LIMIT_MB,
    )


@pytest.fixture
def runtime_definitions(
    runtime_image_definitions: RuntimeImageDefinitions,
    runtime_spec_definitions: RuntimeSpecDefinitions,
) -> RuntimeDefinitions:
    return RuntimeDefinitions(
        definition_id=DEFAULT_RUNTIME_DEFINITION_ID,
        image=runtime_image_definitions,
        spec=runtime_spec_definitions,
    )


@pytest.fixture
def session_runtime_id() -> UUID:
    return DEFAULT_SESSION_RUNTIME_ID


@pytest.fixture
def runtime_factory() -> Callable[..., Runtime]:
    def _factory(
        *,
        runtime_id: UUID = DEFAULT_RUNTIME_ID,
        runtime_resource_id: ResourceId | str | None = None,
        network_resource_ids: list[ResourceId | str] | None = None,
        volume_resource_ids: list[ResourceId | str] | None = None,
    ) -> Runtime:
        return Runtime(
            runtime_id=runtime_id,
            runtime_resource_id=runtime_resource_id,
            network_resource_ids=network_resource_ids or [],
            volume_resource_ids=volume_resource_ids or [],
        )

    return _factory


@pytest.fixture
def runtime(runtime_factory: Callable[..., Runtime]) -> Runtime:
    return runtime_factory()


@pytest.fixture
def session_factory() -> Callable[..., Session]:
    def _factory(
        *,
        session_id: UUID = DEFAULT_SESSION_ID,
        runtime_id: UUID = DEFAULT_SESSION_RUNTIME_ID,
        session_status: SessionStatus = SessionStatus.ACTIVE,
        activated_at: datetime | None = None,
        inactivated_at: datetime | None = None,
        expired_at: datetime | None = None,
    ) -> Session:
        return Session(
            session_id=session_id,
            runtime_id=runtime_id,
            session_status=session_status,
            activated_at=activated_at or datetime.now(tz=timezone.utc),
            inactivated_at=inactivated_at,
            expired_at=expired_at,
        )

    return _factory


@pytest.fixture
def active_session(session_factory: Callable[..., Session]) -> Session:
    return session_factory()
