from enum import Enum


class RuntimeEnvironmentStatus(Enum):
    CREATING = "CREATING"
    RUNNING = "RUNNING"
    FAILED = "FAILED"
    REMOVING = "REMOVING"
    REMOVED = "REMOVED"
    EXPIRED = "EXPIRED"
