from dataclasses import dataclass

from src.app.exceptions import DomainValidationError


@dataclass(frozen=True)
class RuntimeSpecDefinitions:
    cpu_limit: int
    memory_limit_mb: int

    def __post_init__(self) -> None:
        if not self._is_positive_int(self.cpu_limit):
            raise DomainValidationError("invalid runtime cpu limit")
        if not self._is_positive_int(self.memory_limit_mb):
            raise DomainValidationError("invalid runtime memory limit")

    @staticmethod
    def _is_positive_int(value: object) -> bool:
        return isinstance(value, int) and not isinstance(value, bool) and value > 0
