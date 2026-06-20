from enum import Enum


class RuntimeEnvironmentResourceStatus(Enum):
    """外部実行環境リソース全体の状態を表す値。"""

    CREATING = "CREATING"
    RUNNING = "RUNNING"
    STOPPED = "STOPPED"
    FAILED = "FAILED"
    NOT_FOUND = "NOT_FOUND"
    UNKNOWN = "UNKNOWN"
