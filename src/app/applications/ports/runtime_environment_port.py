from abc import ABC, abstractmethod

from src.app.domain.models.runtime_definitions import RuntimeEnvironmentDefinitions
from src.app.domain.models.runtime import RuntimeEnvironment
from src.app.applications.ports.models import RuntimeEnvironmentResources, RuntimeResourceStatusSet


class RuntimeEnvironmentPort(ABC):
    @abstractmethod
    def run(self, environment_definition:RuntimeEnvironmentDefinitions) -> RuntimeEnvironmentResources:...
    
    @abstractmethod
    def stop(self, environment:RuntimeEnvironment) -> None:...
    
    @abstractmethod
    def remove(self, environment:RuntimeEnvironment) -> None:...

    @abstractmethod
    def get_runtimes_status(self, environment:RuntimeEnvironment) -> list[RuntimeResourceStatusSet]:...
