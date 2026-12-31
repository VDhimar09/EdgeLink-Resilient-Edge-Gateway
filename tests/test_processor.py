from src.edgelink.events import Event, Priority
from src.edgelink.filter import EventFilter
from src.edgelink.queue import EventQueue
from src.edgelink.delivery import EventProcessor


def test_processor_stores_important_events(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    processor = EventProcessor(
        event_filter=EventFilter(),
        event_queue=queue,
    )

    event = Event.create(
        "EVT-201",
        Priority.HIGH,
        "Important event",
    )

    result = processor.process(event)

    assert result is True
    assert len(queue.get_pending()) == 1


def test_processor_ignores_low_priority_events(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    processor = EventProcessor(
        event_filter=EventFilter(),
        event_queue=queue,
    )

    event = Event.create(
        "EVT-202",
        Priority.LOW,
        "Low priority event",
    )

    result = processor.process(event)

    assert result is False
    assert len(queue.get_pending()) == 0


def test_processor_reports_duplicate_as_not_queued(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    processor = EventProcessor(
        event_filter=EventFilter(),
        event_queue=queue,
    )

    event = Event.create(
        "EVT-203",
        Priority.HIGH,
        "Important event",
    )

    assert processor.process(event) is True
    assert processor.process(event) is False
    assert len(queue.get_pending()) == 1

    queue.mark_delivered("EVT-203")

    assert processor.process(event) is False
    assert queue.get_pending() == []
