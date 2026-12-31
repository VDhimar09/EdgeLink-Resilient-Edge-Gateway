from pathlib import Path

from src.edgelink.events import Event, Priority
from src.edgelink.filter import EventFilter
from src.edgelink.queue import EventQueue
from src.edgelink.delivery import EventProcessor, DeliverySimulator

DEMO_DATABASE = "demo_edgelink.db"


def main():
    print("\n=== EdgeLink Demonstration ===\n")

    # Start fresh: events delivered by an earlier run would be ignored.
    Path(DEMO_DATABASE).unlink(missing_ok=True)

    event_queue = EventQueue(DEMO_DATABASE)
    event_filter = EventFilter(Priority.MEDIUM)
    processor = EventProcessor(event_filter, event_queue)

    delivery = DeliverySimulator(
        event_queue,
        expected_token="demo-token"
    )

    events = [
        Event.create("EVT-001", Priority.LOW, "Low priority event"),
        Event.create("EVT-002", Priority.MEDIUM, "Medium priority event"),
        Event.create("EVT-003", Priority.HIGH, "High priority event"),
    ]

    print("1. Processing incoming events:")

    for event in events:
        accepted = processor.process(event)
        result = "QUEUED" if accepted else "FILTERED OUT"
        print(f"   {event.event_id}: {event.priority.value} - {result}")

    print("\n2. Simulating network outage:")

    delivered = delivery.deliver(False, "demo-token")
    print(f"   Delivered: {delivered}")
    print(f"   Pending events: {len(event_queue.get_pending())}")

    print("\n3. Simulating network recovery:")

    delivered = delivery.deliver(True, "demo-token")
    print(f"   Delivered: {delivered}")
    print(f"   Pending events: {len(event_queue.get_pending())}")

    print("\n=== Demonstration Complete ===")


if __name__ == "__main__":
    main()