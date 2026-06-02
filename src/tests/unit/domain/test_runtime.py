from collections.abc import Callable
from uuid import UUID

import pytest

from src.app.domain.models.runtime import ResourceId, Runtime
from src.app.exceptions import DomainValidationError


def test_new_success_create_runtime_without_resource_ids() -> None:
    """Runtime.new() が新規 Runtime をリソースID未設定の状態で作成することを確認する。"""
    runtime = Runtime.new()

    assert isinstance(runtime.runtime_id, UUID)
    assert runtime.runtime_resource_id is None
    assert runtime.network_resource_ids == []
    assert runtime.volume_resource_ids == []


def test_set_runtime_resource_id_success_accept_non_blank_value(
    runtime: Runtime,
    runtime_resource_id: ResourceId,
) -> None:
    """ResourceId を Runtime に設定できることを確認する。"""
    runtime.set_runtime_resource_id(runtime_resource_id)

    assert runtime.runtime_resource_id == runtime_resource_id


def test_set_runtime_resource_id_success_convert_str_to_runtime_resource_id(
    runtime: Runtime,
    runtime_resource_id_value: str,
) -> None:
    """str の runtime_resource_id を ResourceId に変換して Runtime に設定できることを確認する。"""
    runtime.set_runtime_resource_id(runtime_resource_id_value)

    assert runtime.runtime_resource_id == ResourceId(runtime_resource_id_value)


@pytest.mark.parametrize("invalid_runtime_resource_id", ["", " ", "  ", "\t", "\n"])
def test_set_runtime_resource_id_failure_reject_blank_str(
    runtime: Runtime,
    runtime_resource_id: ResourceId,
    invalid_runtime_resource_id: str,
) -> None:
    """空文字または空白のみの str は ResourceId として Runtime に設定できないことを確認する。"""
    runtime.set_runtime_resource_id(runtime_resource_id)

    with pytest.raises(DomainValidationError):
        runtime.set_runtime_resource_id(invalid_runtime_resource_id)

    assert runtime.runtime_resource_id == runtime_resource_id


def test_runtime_success_convert_str_runtime_resource_id_on_init(
    runtime_factory: Callable[..., Runtime],
    runtime_resource_id_value: str,
) -> None:
    """str の runtime_resource_id で Runtime を作成しても ResourceId として保持されることを確認する。"""
    runtime = runtime_factory(runtime_resource_id=runtime_resource_id_value)

    assert runtime.runtime_resource_id == ResourceId(runtime_resource_id_value)


def test_runtime_resource_id_success_convert_str_on_assignment(
    runtime: Runtime,
    runtime_resource_id_value: str,
) -> None:
    """str の runtime_resource_id を直接設定しても ResourceId として保持されることを確認する。"""
    runtime.runtime_resource_id = runtime_resource_id_value

    assert runtime.runtime_resource_id == ResourceId(runtime_resource_id_value)


def test_runtime_success_convert_str_network_and_volume_resource_ids_on_init(
    runtime_factory: Callable[..., Runtime],
) -> None:
    """str の network_resource_ids と volume_resource_ids で Runtime を作成しても ResourceId として保持されることを確認する。"""
    runtime = runtime_factory(
        network_resource_ids=["network-1"],
        volume_resource_ids=["volume-1"],
    )

    assert runtime.network_resource_ids == [ResourceId("network-1")]
    assert runtime.volume_resource_ids == [ResourceId("volume-1")]


def test_runtime_resource_ids_success_convert_str_on_assignment(runtime: Runtime) -> None:
    """str の network_resource_ids と volume_resource_ids を直接設定しても ResourceId として保持されることを確認する。"""
    runtime.network_resource_ids = ["network-1"]
    runtime.volume_resource_ids = ["volume-1"]

    assert runtime.network_resource_ids == [ResourceId("network-1")]
    assert runtime.volume_resource_ids == [ResourceId("volume-1")]


def test_resource_id_success_create_with_non_blank_value(runtime_resource_id_value: str) -> None:
    """空白のみではない値で ResourceId を作成できることを確認する。"""
    runtime_resource_id = ResourceId(runtime_resource_id_value)

    assert runtime_resource_id.value == runtime_resource_id_value


@pytest.mark.parametrize("runtime_resource_id", ["", " ", "  ", "\t", "\n"])
def test_resource_id_failure_reject_blank_value(runtime_resource_id: str) -> None:
    """空文字または空白のみの resource_id では ResourceId を作成できないことを確認する。"""
    with pytest.raises(DomainValidationError):
        ResourceId(runtime_resource_id)
