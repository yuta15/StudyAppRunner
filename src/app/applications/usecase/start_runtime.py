from sqlmodel import Session as DBSession

from src.app.applications.ports import RuntimeEnvironmentPort
from src.app.applications.usecase.dto import StartRuntimeResult
from src.app.domain.models.runtime import RuntimeEnvironment
from src.app.domain.models.session import Session
from src.app.domain.models.runtime_definitions import RuntimeNameVO
from src.app.domain.repositories import (
    RuntimeEnvironmentDefinitionRepository,
    RuntimeEnvironmentRepository,
    SessionRepository,
)


class StartRuntime:
    """RuntimeName から RuntimeEnvironment を作成し、外部実行リソースを起動する usecase。"""

    def __init__(
        self,
        runtime_environment_definition_repository: RuntimeEnvironmentDefinitionRepository,
        runtime_environment_repository: RuntimeEnvironmentRepository,
        session_repository: SessionRepository,
        runtime_environment_port: RuntimeEnvironmentPort,
        db_session: DBSession,
    ) -> None:
        self._runtime_environment_definition_repository = runtime_environment_definition_repository
        self._runtime_environment_repository = runtime_environment_repository
        self._session_repository = session_repository
        self._runtime_environment_port = runtime_environment_port
        self._db_session = db_session

    def exec(self, runtime_name: str) -> StartRuntimeResult:
        runtime_environment_definition = self._runtime_environment_definition_repository.get_by_name(
            environment_name=RuntimeNameVO(value=runtime_name),
        )
        runtime_environment = RuntimeEnvironment.new(
            runtime_environment_definition=runtime_environment_definition,
        )
        session = Session.new(runtime_environment_id=runtime_environment.runtime_environment_id)

        try:
            self._save_runtime_environment_and_session(runtime_environment=runtime_environment, session=session)
            self._runtime_environment_port.run(runtime_environment=runtime_environment, session=session)
            runtime_environment.to_running()
            self._save_runtime_environment(runtime_environment=runtime_environment)
        except Exception:
            # 外部リソース作成に失敗した事実を永続化してから、原因の例外を呼び出し元へ返す。
            runtime_environment.to_failed()
            session.to_inactive()
            self._save_runtime_environment_and_session(runtime_environment=runtime_environment, session=session)
            raise

        return StartRuntimeResult(
            runtime_environment_id=runtime_environment.runtime_environment_id,
            session_id=session.session_id,
        )

    def _save_runtime_environment(self, runtime_environment: RuntimeEnvironment) -> None:
        with self._db_session.begin():
            self._runtime_environment_repository.save(runtime_environment=runtime_environment)

    def _save_runtime_environment_and_session(self, runtime_environment: RuntimeEnvironment, session: Session) -> None:
        with self._db_session.begin():
            self._runtime_environment_repository.save(runtime_environment=runtime_environment)
            self._session_repository.save(session=session)
