
from src.edgelink.events import Event, Priority


class EventFilter:
    """Decides which events should be transmitted."""

    def __init__(self, minimum_priority: Priority = Priority.MEDIUM):
        self.minimum_priority = minimum_priority

    def should_transmit(self, event: Event) -> bool:
        priority_order = {
            Priority.LOW: 1,
            Priority.MEDIUM: 2,
            Priority.HIGH: 3,
        }

        return (
            priority_order[event.priority]
            >= priority_order[self.minimum_priority]
        )
