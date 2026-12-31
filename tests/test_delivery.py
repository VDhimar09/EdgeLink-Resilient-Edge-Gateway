
import pytest

from src.edgelink.events import Event, Priority
from src.edgelink.queue import EventQueue
from src.edgelink.delivery import DeliverySimulator


TEST_TOKEN = "test-token-123"


def create_delivery(queue):
    return DeliverySimulator(
        queue,
        expected_token=TEST_TOKEN,
    )


def test_events_remain_queued_when_offline(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    event = Event.create(
        "EVT-301", Priority.HIGH, "Important event"
    )
    queue.add(event)

    delivery = create_delivery(queue)

    result = delivery.deliver(
        is_online=False,
        access_token=TEST_TOKEN,
    )

    assert result == 0
    assert len(queue.get_pending()) == 1


def test_events_deliver_when_connection_returns(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    event = Event.create(
        "EVT-302", Priority.HIGH, "Important event"
    )
    queue.add(event)

    delivery = create_delivery(queue)

    result = delivery.deliver(
        is_online=True,
        access_token=TEST_TOKEN,
    )

    assert result == 1
    assert len(queue.get_pending()) == 0


def test_multiple_events_deliver_when_online(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    for number in range(3):
        event = Event.create(
            f"EVT-30{number + 3}",
            Priority.HIGH,
            f"Important event {number + 1}",
        )
        queue.add(event)

    delivery = create_delivery(queue)

    result = delivery.deliver(
        is_online=True,
        access_token=TEST_TOKEN,
    )

    assert result == 3
    assert len(queue.get_pending()) == 0


def test_failed_event_remains_pending(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    event = Event.create(
        "EVT-401", Priority.HIGH, "Important event"
    )
    queue.add(event)

    delivery = create_delivery(queue)

    result = delivery.deliver(
        is_online=True,
        access_token=TEST_TOKEN,
        failed_event_ids={"EVT-401"},
    )

    assert result == 0
    assert len(queue.get_pending()) == 1


def test_successful_events_deliver_while_one_fails(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    for number in range(3):
        event = Event.create(
            f"EVT-40{number + 2}",
            Priority.HIGH,
            f"Event {number + 1}",
        )
        queue.add(event)

    delivery = create_delivery(queue)

    result = delivery.deliver(
        is_online=True,
        access_token=TEST_TOKEN,
        failed_event_ids={"EVT-402"},
    )

    assert result == 2
    assert len(queue.get_pending()) == 1
    assert queue.get_pending()[0]["event_id"] == "EVT-402"


def test_delivery_rejects_invalid_token(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    event = Event.create(
        "EVT-501", Priority.HIGH, "Important event"
    )
    queue.add(event)

    delivery = create_delivery(queue)

    with pytest.raises(PermissionError):
        delivery.deliver(
            is_online=True,
            access_token="wrong-token",
        )

    assert len(queue.get_pending()) == 1


def test_delivery_accepts_valid_token(tmp_path):
    queue = EventQueue(str(tmp_path / "test.db"))

    event = Event.create(
        "EVT-502", Priority.HIGH, "Important event"
    )
    queue.add(event)

    delivery = create_delivery(queue)

    result = delivery.deliver(
        is_online=True,
        access_token=TEST_TOKEN,
    )

    assert result == 1
    assert len(queue.get_pending()) == 0
