from enum import Enum


class EnvironmentStatus(Enum):
    CREATING="CREATING"
    RUNNING = "RUNNING"
    STOPPING="STOPPING"
    STOPPED="STOPPED"
    FAILED="FAILED"
    EXPIRED="EXPIRED"
