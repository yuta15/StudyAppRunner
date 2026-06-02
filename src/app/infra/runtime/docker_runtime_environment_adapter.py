from docker.client import DockerClient
from docker.errors import DockerException, NotFound

from src.app.applications.ports.models import (
    RuntimeEnvironmentResources,
    RuntimeResourceBinding,
    RuntimeResourceStatus,
    RuntimeResourceStatusSet,
)
from src.app.domain.models.runtime import ResourceId, RuntimeEnvironment
from src.app.domain.models.runtime_definitions import RuntimeEnvironmentDefinitions
from src.app.applications.ports import RuntimeEnvironmentPort
from src.app.exceptions import DomainValidationError, RuntimeResourceError


class DockerRuntimeEnvironmentAdapter(RuntimeEnvironmentPort):
    """
    Dockerを使って RuntimeEnvironment 配下の Runtime 実行リソースを操作する Adapter。
    """

    def __init__(
        self,
        docker_client: DockerClient,
        command: str,
        working_dir: str,
        ttl_minutes: int,
    ) -> None:
        if ttl_minutes <= 0:
            raise ValueError("ttl_minutes must be positive")

        self._docker_client = docker_client
        self._command = command
        self._working_dir = working_dir
        self._ttl_minutes = ttl_minutes

    def run(self, environment_definition: RuntimeEnvironmentDefinitions) -> RuntimeEnvironmentResources:
        """
        RuntimeEnvironmentDefinitions に従って Docker コンテナ群を作成・起動する。
        """
        created_resource_ids: list[str] = []
        runtime_resources: list[RuntimeResourceBinding] = []

        try:
            for runtime_definition in environment_definition.runtime_definitions:
                container = self._docker_client.containers.run(
                    image=runtime_definition.image.image_name,
                    command=self._command,
                    working_dir=self._working_dir,
                    name=f"studyapp-runtime-{environment_definition.environment_id}-{runtime_definition.definition_id}",
                    detach=True,
                    tty=True,
                    stdin_open=True,
                    labels={
                        "study_app.managed": "true",
                        "study_app.environment_id": str(environment_definition.environment_id),
                        "study_app.runtime_definition_id": str(runtime_definition.definition_id),
                    },
                    nano_cpus=runtime_definition.spec.cpu_limit * 1_000_000_000,
                    mem_limit=f"{runtime_definition.spec.memory_limit_mb}m",
                )
                created_resource_ids.append(container.id)
                runtime_resources.append(
                    RuntimeResourceBinding(
                        runtime_definition_id=runtime_definition.definition_id,
                        runtime_resource_id=ResourceId(container.id),
                        network_resource_ids=[],
                        volume_resource_ids=[],
                    )
                )
        except (DockerException, DomainValidationError) as error:
            self._cleanup_created_containers(created_resource_ids)
            raise RuntimeResourceError("failed to run runtime environment") from error

        return RuntimeEnvironmentResources(
            environment_id=environment_definition.environment_id,
            runtimes=runtime_resources,
            shared_network_resource_ids=[],
            shared_volume_resource_ids=[],
        )

    def stop(self, environment: RuntimeEnvironment) -> None:
        """
        RuntimeEnvironment 配下の Docker コンテナを停止する。
        """
        try:
            for runtime in environment.runtimes:
                if runtime.runtime_resource_id is None:
                    raise RuntimeResourceError("runtime resource id is not set")

                try:
                    container = self._docker_client.containers.get(runtime.runtime_resource_id.value)
                    container.stop()
                except NotFound:
                    continue
        except DockerException as error:
            raise RuntimeResourceError("failed to stop runtime environment") from error

    def remove(self, environment: RuntimeEnvironment) -> None:
        """
        RuntimeEnvironment 配下の Docker コンテナを削除する。
        """
        try:
            for runtime in environment.runtimes:
                if runtime.runtime_resource_id is None:
                    raise RuntimeResourceError("runtime resource id is not set")

                try:
                    container = self._docker_client.containers.get(runtime.runtime_resource_id.value)
                    container.remove(force=True)
                except NotFound:
                    continue
        except DockerException as error:
            raise RuntimeResourceError("failed to remove runtime environment") from error

    def get_runtime_status(self, environment: RuntimeEnvironment) -> list[RuntimeResourceStatusSet]:
        """
        RuntimeEnvironment 配下の Docker コンテナ状態を取得する。
        """
        runtime_statuses: list[RuntimeResourceStatusSet] = []

        try:
            for runtime in environment.runtimes:
                if runtime.runtime_resource_id is None:
                    raise RuntimeResourceError("runtime resource id is not set")

                try:
                    container = self._docker_client.containers.get(runtime.runtime_resource_id.value)
                except NotFound:
                    runtime_statuses.append(
                        RuntimeResourceStatusSet(
                            runtime_resource_id=runtime.runtime_resource_id,
                            status=RuntimeResourceStatus.NOT_FOUND,
                        )
                    )
                    continue

                if container.status == "running":
                    runtime_status = RuntimeResourceStatus.RUNNING
                else:
                    runtime_status = RuntimeResourceStatus.STOPPED

                runtime_statuses.append(
                    RuntimeResourceStatusSet(
                        runtime_resource_id=runtime.runtime_resource_id,
                        status=runtime_status,
                    )
                )
        except DockerException as error:
            raise RuntimeResourceError("failed to get runtime status") from error

        return runtime_statuses

    def _cleanup_created_containers(self, runtime_resource_ids: list[str]) -> None:
        for runtime_resource_id in runtime_resource_ids:
            try:
                container = self._docker_client.containers.get(runtime_resource_id)
                container.remove(force=True)
            except DockerException:
                # run失敗時の後始末なので、元の例外を優先する。
                pass
