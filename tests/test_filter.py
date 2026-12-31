
from src.edgelink.events import Event, Priority
from src.edgelink.filter import EventFilter


def test_create_event():
    event = Event.create(
        event_id="EVT-001",
        priority=Priority.HIGH,
        message="Important event detected",
    )

    assert event.event_id == "EVT-001"
    assert event.priority == Priority.HIGH
    assert event.message == "Important event detected"
    assert event.timestamp is not None


def test_filter_rejects_low_priority():
    event_filter = EventFilter()

    event = Event.create(
        "EVT-002",
        Priority.LOW,
        "Low priority event",
    )

    assert event_filter.should_transmit(event) is False


def test_filter_accepts_medium_priority():
    event_filter = EventFilter()

    event = Event.create(
        "EVT-003",
        Priority.MEDIUM,
        "Medium priority event",
    )

    assert event_filter.should_transmit(event) is True


def test_filter_accepts_high_priority():
    event_filter = EventFilter()

    event = Event.create(
        "EVT-004",
        Priority.HIGH,
        "High priority event",
    )

    assert event_filter.should_transmit(event) is True
