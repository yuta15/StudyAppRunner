import pytest

from src.app.domain.models.runtime_definitions import (
    RuntimeDefinitions,
    RuntimeImageDefinitions,
    RuntimeSpecDefinitions,
)
from src.app.exceptions import DomainValidationError
from src.tests.unit.domain.parameters import (
    DEFAULT_RUNTIME_CPU_LIMIT,
    DEFAULT_RUNTIME_DEFINITION_ID,
    DEFAULT_RUNTIME_IMAGE_ID,
    DEFAULT_RUNTIME_IMAGE_NAME,
    DEFAULT_RUNTIME_MEMORY_LIMIT_MB,
)


def test_runtime_image_definitions_success_create_with_non_blank_image_name() -> None:
    """RuntimeImageDefinitions が image_id と空白ではない image_name で作成できることを確認する。"""
    image = RuntimeImageDefinitions(
        image_id=DEFAULT_RUNTIME_IMAGE_ID,
        image_name=DEFAULT_RUNTIME_IMAGE_NAME,
    )

    assert image.image_id == DEFAULT_RUNTIME_IMAGE_ID
    assert image.image_name == DEFAULT_RUNTIME_IMAGE_NAME


@pytest.mark.parametrize("image_name", ["", " ", "  ", "\t", "\n"])
def test_runtime_image_definitions_failure_reject_blank_image_name(image_name: str) -> None:
    """空文字または空白のみの image_name では RuntimeImageDefinitions を作成できないことを確認する。"""
    with pytest.raises(DomainValidationError):
        RuntimeImageDefinitions(image_id=DEFAULT_RUNTIME_IMAGE_ID, image_name=image_name)


def test_runtime_spec_definitions_success_create_with_positive_resource_limits() -> None:
    """RuntimeSpecDefinitions が正の CPU と memory の制限値で作成できることを確認する。"""
    spec = RuntimeSpecDefinitions(
        cpu_limit=DEFAULT_RUNTIME_CPU_LIMIT,
        memory_limit_mb=DEFAULT_RUNTIME_MEMORY_LIMIT_MB,
    )

    assert spec.cpu_limit == DEFAULT_RUNTIME_CPU_LIMIT
    assert spec.memory_limit_mb == DEFAULT_RUNTIME_MEMORY_LIMIT_MB


@pytest.mark.parametrize(
    ("cpu_limit", "memory_limit_mb"),
    [
        (0, DEFAULT_RUNTIME_MEMORY_LIMIT_MB),
        (-1, DEFAULT_RUNTIME_MEMORY_LIMIT_MB),
        (DEFAULT_RUNTIME_CPU_LIMIT, 0),
        (DEFAULT_RUNTIME_CPU_LIMIT, -1),
    ],
)
def test_runtime_spec_definitions_failure_reject_not_positive_resource_limits(
    cpu_limit: int,
    memory_limit_mb: int,
) -> None:
    """0 以下の CPU または memory の制限値では RuntimeSpecDefinitions を作成できないことを確認する。"""
    with pytest.raises(DomainValidationError):
        RuntimeSpecDefinitions(cpu_limit=cpu_limit, memory_limit_mb=memory_limit_mb)


def test_runtime_definitions_success_create_with_image_and_spec(
    runtime_image_definitions: RuntimeImageDefinitions,
    runtime_spec_definitions: RuntimeSpecDefinitions,
) -> None:
    """RuntimeDefinitions が image と spec をまとめる Aggregate として作成できることを確認する。"""
    definition = RuntimeDefinitions(
        definition_id=DEFAULT_RUNTIME_DEFINITION_ID,
        image=runtime_image_definitions,
        spec=runtime_spec_definitions,
    )

    assert definition.definition_id == DEFAULT_RUNTIME_DEFINITION_ID
    assert definition.image == runtime_image_definitions
    assert definition.spec == runtime_spec_definitions


@pytest.mark.parametrize(
    ("definition_id", "image", "spec"),
    [
        (
            "invalid-id",
            RuntimeImageDefinitions(DEFAULT_RUNTIME_IMAGE_ID, DEFAULT_RUNTIME_IMAGE_NAME),
            RuntimeSpecDefinitions(1, 512),
        ),
        (
            DEFAULT_RUNTIME_DEFINITION_ID,
            object(),
            RuntimeSpecDefinitions(DEFAULT_RUNTIME_CPU_LIMIT, DEFAULT_RUNTIME_MEMORY_LIMIT_MB),
        ),
        (
            DEFAULT_RUNTIME_DEFINITION_ID,
            RuntimeImageDefinitions(DEFAULT_RUNTIME_IMAGE_ID, DEFAULT_RUNTIME_IMAGE_NAME),
            object(),
        ),
    ],
)
def test_runtime_definitions_failure_reject_invalid_aggregate_parts(
    definition_id: object,
    image: object,
    spec: object,
) -> None:
    """不正な ID、image、spec では RuntimeDefinitions を作成できないことを確認する。"""
    with pytest.raises(DomainValidationError):
        RuntimeDefinitions(
            definition_id=definition_id,
            image=image,
            spec=spec,
        )
