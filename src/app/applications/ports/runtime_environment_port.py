from abc import ABC, abstractmethod

from src.app.applications.ports.runtime_environment_models import RuntimeEnvironmentResourceStatus
from src.app.domain.models.runtime import RuntimeEnvironment
from src.app.domain.models.session import Session


class RuntimeEnvironmentPort(ABC):
    """RuntimeEnvironment の外部実行リソースを操作する port。"""

    @abstractmethod
    def run(self, runtime_environment: RuntimeEnvironment, session: Session) -> None:
        """RuntimeEnvironment と Session に従って外部実行リソースを作成・起動する。"""

    @abstractmethod
    def stop(self, runtime_environment: RuntimeEnvironment) -> None:
        """RuntimeEnvironment に紐づく外部実行リソースを停止する。"""

    @abstractmethod
    def remove(self, runtime_environment: RuntimeEnvironment) -> None:
        """RuntimeEnvironment に紐づく外部実行リソースを削除する。"""

    @abstractmethod
    def get_runtime_status(self, runtime_environment: RuntimeEnvironment) -> RuntimeEnvironmentResourceStatus:
        """RuntimeEnvironment に紐づく外部実行リソース全体の状態を取得する。"""
