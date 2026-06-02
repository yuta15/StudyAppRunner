from dataclasses import dataclass
from datetime import datetime, timedelta, timezone, tzinfo
from typing import Self
from uuid import UUID, uuid4

from src.app.domain.models.runtime.entities.runtime import Runtime
from src.app.domain.models.runtime.enum import EnvironmentStatus
from src.app.exceptions import DomainValidationError


@dataclass
class RuntimeEnvironment:
    environment_id: UUID
    created_at: datetime
    expires_at: datetime
    environment_status: EnvironmentStatus
    runtimes: list[Runtime]

    def __post_init__(self) -> None:
        if not isinstance(self.environment_id, UUID):
            raise DomainValidationError("invalid runtime environment id")
        if not isinstance(self.created_at, datetime):
            raise DomainValidationError("invalid runtime environment created_at")
        if not isinstance(self.expires_at, datetime):
            raise DomainValidationError("invalid runtime environment expires_at")
        if not self._has_same_timezone_awareness(self.created_at, self.expires_at):
            raise DomainValidationError("invalid runtime environment expires_at")
        if self.expires_at <= self.created_at:
            raise DomainValidationError("invalid runtime environment expires_at")
        if not isinstance(self.environment_status, EnvironmentStatus):
            raise DomainValidationError("invalid runtime environment status")
        if not self._has_runtimes(self.runtimes):
            raise DomainValidationError("invalid runtimes")

    @classmethod
    def new(
        cls,
        runtimes: list[Runtime],
        ttl_minutes: int,
        now: datetime | None = None,
        environment_id: UUID | None = None,
    ) -> Self:
        if not cls._is_positive_int(ttl_minutes):
            raise DomainValidationError("invalid runtime environment ttl")

        created_at = cls._datetime_or_now(now)

        return cls(
            environment_id=environment_id if environment_id is not None else uuid4(),
            created_at=created_at,
            expires_at=created_at + timedelta(minutes=ttl_minutes),
            environment_status=EnvironmentStatus.CREATING,
            runtimes=runtimes,
        )

    def to_running(self) -> None:
        self.environment_status = EnvironmentStatus.RUNNING

    def to_stopping(self) -> None:
        self.environment_status = EnvironmentStatus.STOPPING

    def to_stopped(self) -> None:
        self.environment_status = EnvironmentStatus.STOPPED

    def to_failed(self) -> None:
        self.environment_status = EnvironmentStatus.FAILED

    def to_expired(self) -> None:
        self.environment_status = EnvironmentStatus.EXPIRED

    def is_expired(self, now: datetime | None = None) -> bool:
        current = self._datetime_or_now(now, timezone_info=self.expires_at.tzinfo)
        return current >= self.expires_at

    @staticmethod
    def _datetime_or_now(now: datetime | None, timezone_info: tzinfo | None = timezone.utc) -> datetime:
        if now is None:
            return datetime.now(tz=timezone_info)
        if not isinstance(now, datetime):
            raise DomainValidationError("invalid runtime environment datetime")
        return now

    @classmethod
    def _has_same_timezone_awareness(cls, created_at: datetime, expires_at: datetime) -> bool:
        return cls._is_timezone_aware(created_at) == cls._is_timezone_aware(expires_at)

    @staticmethod
    def _is_timezone_aware(value: datetime) -> bool:
        return value.utcoffset() is not None

    @staticmethod
    def _has_runtimes(runtimes: object) -> bool:
        if not isinstance(runtimes, list) or not runtimes:
            return False
        return all(isinstance(runtime, Runtime) for runtime in runtimes)

    @staticmethod
    def _is_positive_int(value: object) -> bool:
        return isinstance(value, int) and not isinstance(value, bool) and value > 0
