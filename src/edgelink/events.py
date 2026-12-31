from dataclasses import dataclass
from datetime import datetime, timezone
from enum import Enum


class Priority(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"


@dataclass
class Event:
    event_id: str
    priority: Priority
    message: str
    timestamp: datetime

    @classmethod
    def create(
        cls,
        event_id: str,
        priority: Priority,
        message: str,
    ) -> "Event":
        return cls(
            event_id=event_id,
            priority=priority,
            message=message,
            timestamp=datetime.now(timezone.utc),
        )
