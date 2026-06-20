from uuid import UUID

from sqlmodel import Session as DBSession

from src.app.applications.ports import RuntimeEnvironmentPort
from src.app.applications.usecase.dto import StopRuntimeResult
from src.app.domain.models.runtime import RuntimeEnvironment
from src.app.domain.models.session import Session
from src.app.domain.repositories import RuntimeEnvironmentRepository, SessionRepository


class StopRuntime:
    """Session に紐づく RuntimeEnvironment の外部実行リソースを停止する usecase。"""

    def __init__(
        self,
        runtime_environment_repository: RuntimeEnvironmentRepository,
        session_repository: SessionRepository,
        runtime_environment_port: RuntimeEnvironmentPort,
        db_session: DBSession,
    ) -> None:
        self._runtime_environment_repository = runtime_environment_repository
        self._session_repository = session_repository
        self._runtime_environment_port = runtime_environment_port
        self._db_session = db_session

    def exec(self, session_id: UUID) -> StopRuntimeResult:
        session = self._session_repository.get(session_id=session_id)
        runtime_environment = self._runtime_environment_repository.get(
            runtime_environment_id=session.runtime_environment_id,
        )

        try:
            runtime_environment.to_removing()
            session.to_inactive()
            self._save_runtime_environment_and_session(runtime_environment=runtime_environment, session=session)
            self._runtime_environment_port.stop(runtime_environment=runtime_environment)
            runtime_environment.to_removed()
            self._save_runtime_environment(runtime_environment=runtime_environment)
        except Exception:
            # 外部リソース停止に失敗した事実を永続化してから、原因の例外を呼び出し元へ返す。
            runtime_environment.to_failed()
            session.to_inactive()
            self._save_runtime_environment_and_session(runtime_environment=runtime_environment, session=session)
            raise

        return StopRuntimeResult(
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
