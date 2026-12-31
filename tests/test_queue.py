from src.edgelink.events import Event, Priority
from src.edgelink.queue import EventQueue


def test_queue_stores_event(tmp_path):
    database = tmp_path / "test.db"
    queue = EventQueue(str(database))

    event = Event.create(
        "EVT-101",
        Priority.HIGH,
        "Important event",
    )

    queue.add(event)

    pending = queue.get_pending()

    assert len(pending) == 1
    assert pending[0]["event_id"] == "EVT-101"
    assert pending[0]["status"] == "PENDING"


def test_queue_prevents_duplicate_events(tmp_path):
    database = tmp_path / "test.db"
    queue = EventQueue(str(database))

    event = Event.create(
        "EVT-102",
        Priority.HIGH,
        "Important event",
    )

    queue.add(event)
    queue.add(event)

    assert len(queue.get_pending()) == 1


def test_queue_marks_event_delivered(tmp_path):
    database = tmp_path / "test.db"
    queue = EventQueue(str(database))

    event = Event.create(
        "EVT-103",
        Priority.MEDIUM,
        "Test event",
    )

    queue.add(event)
    queue.mark_delivered("EVT-103")

    assert queue.get_pending() == []
