from collections.abc import Callable
from unittest.mock import MagicMock

import pytest

from src.app.applications.ports import RuntimePort
from src.app.applications.usecase.dependencies import RemoveRuntimeDependencies
from src.app.applications.usecase.remove_runtime import RemoveRuntime
from src.app.domain.models.runtime import ResourceId, Runtime
from src.app.domain.repositories import RuntimeRepository
from src.app.exceptions import DomainValidationError, RuntimeResourceError


def test_exec_success_remove_runtime_resource(
    db_session_stub: object,
    runtime_factory: Callable[..., Runtime],
    runtime_resource_id: ResourceId,
) -> None:
    """Runtime の resource_id を指定して Runtime リソースを削除できることを確認する。"""
    runtime = runtime_factory(runtime_resource_id=runtime_resource_id)
    runtime_repository = MagicMock(spec=RuntimeRepository)
    runtime_repository.get.return_value = runtime
    runtime_adapter = MagicMock(spec=RuntimePort)
    usecase = RemoveRuntime(
        session=db_session_stub,
        dependencies=RemoveRuntimeDependencies(
            runtime_adapter=runtime_adapter,
            runtime_repository=runtime_repository,
        ),
    )

    response = usecase.exec(runtime_id=runtime.runtime_id)

    runtime_repository.get.assert_called_once_with(runtime_id=runtime.runtime_id)
    runtime_adapter.remove_runtime.assert_called_once_with(runtime_resource_id=runtime_resource_id)
    runtime_repository.save.assert_not_called()
    assert response.runtime_id == runtime.runtime_id


def test_exec_failure_raise_error_when_runtime_resource_removal_fails(
    db_session_stub: object,
    runtime_factory: Callable[..., Runtime],
    runtime_resource_id: ResourceId,
) -> None:
    """Runtime リソース削除に失敗した場合に例外を再送出することを確認する。"""
    runtime = runtime_factory(runtime_resource_id=runtime_resource_id)
    runtime_repository = MagicMock(spec=RuntimeRepository)
    runtime_repository.get.return_value = runtime
    runtime_adapter = MagicMock(spec=RuntimePort)
    runtime_adapter.remove_runtime.side_effect = RuntimeResourceError("failed to remove runtime resource")
    usecase = RemoveRuntime(
        session=db_session_stub,
        dependencies=RemoveRuntimeDependencies(
            runtime_adapter=runtime_adapter,
            runtime_repository=runtime_repository,
        ),
    )

    with pytest.raises(RuntimeResourceError):
        usecase.exec(runtime_id=runtime.runtime_id)

    runtime_adapter.remove_runtime.assert_called_once_with(runtime_resource_id=runtime_resource_id)
    runtime_repository.save.assert_not_called()


def test_exec_failure_reject_runtime_without_runtime_resource_id(
    db_session_stub: object,
    runtime_factory: Callable[..., Runtime],
) -> None:
    """runtime_resource_id を持たない Runtime では Runtime リソース削除を実行しないことを確認する。"""
    runtime = runtime_factory()
    runtime_repository = MagicMock(spec=RuntimeRepository)
    runtime_repository.get.return_value = runtime
    runtime_adapter = MagicMock(spec=RuntimePort)
    usecase = RemoveRuntime(
        session=db_session_stub,
        dependencies=RemoveRuntimeDependencies(
            runtime_adapter=runtime_adapter,
            runtime_repository=runtime_repository,
        ),
    )

    with pytest.raises(DomainValidationError):
        usecase.exec(runtime_id=runtime.runtime_id)

    runtime_adapter.remove_runtime.assert_not_called()
    runtime_repository.save.assert_not_called()
