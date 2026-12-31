
from src.edgelink.events import Event
from src.edgelink.filter import EventFilter
from src.edgelink.queue import EventQueue


class EventProcessor:
    """Filters incoming events and stores important ones."""

    def __init__(
        self,
        event_filter: EventFilter,
        event_queue: EventQueue,
    ):
        self.event_filter = event_filter
        self.event_queue = event_queue

    def process(self, event: Event) -> bool:
        """Returns True only if the event was newly queued."""
        if not self.event_filter.should_transmit(event):
            return False

        return self.event_queue.add(event)




class DeliverySimulator:
    """Simulates authenticated network delivery."""

    def __init__(
        self,
        event_queue: EventQueue,
        expected_token: str,
    ):
        if not expected_token:
            raise ValueError("Expected token cannot be empty")

        self.event_queue = event_queue
        self.expected_token = expected_token

    def deliver(
        self,
        is_online: bool,
        access_token: str,
        failed_event_ids: set[str] | None = None,
    ) -> int:

        if access_token != self.expected_token:
            raise PermissionError("Authentication failed")

        if not is_online:
            return 0

        if failed_event_ids is None:
            failed_event_ids = set()

        pending_events = self.event_queue.get_pending()
        delivered_count = 0

        for event in pending_events:
            if event["event_id"] in failed_event_ids:
                continue

            self.event_queue.mark_delivered(event["event_id"])
            delivered_count += 1

        return delivered_count



