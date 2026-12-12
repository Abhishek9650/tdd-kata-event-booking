
import pytest
from bson import ObjectId

from app.services.event_service import EventService
from app.db.event_repository import MongoEventRepository


# -------------------------------
# SERVICE TESTS
# -------------------------------

class FakeEventRepository:

    def add_seats(self, event_id, seats):
        return {
            "id": event_id,
            "total_seats": 150,
            "available_seats": 130
        }


def test_admin_can_add_seats_to_event():
    repository = FakeEventRepository()
    service = EventService(repository)

    result = service.add_seats(
        event_id="event123",
        seats=50,
        current_user={"role": "admin"}
    )

    assert result["total_seats"] == 150
    assert result["available_seats"] == 130


def test_non_admin_cannot_add_seats():
    repository = FakeEventRepository()
    service = EventService(repository)

    with pytest.raises(ValueError, match="Admin access required"):
        service.add_seats(
            event_id="event123",
            seats=50,
            current_user={"role": "user"}
        )


def test_cannot_add_zero_or_negative_seats():
    repository = FakeEventRepository()
    service = EventService(repository)

    with pytest.raises(ValueError, match="positive integer"):
        service.add_seats(
            event_id="event123",
            seats=0,
            current_user={"role": "admin"}
        )


# -------------------------------
# REPOSITORY TESTS
# -------------------------------

class FakeEventCollection:

    def __init__(self):
        self.event_id = ObjectId()
        self.event = {
            "_id": self.event_id,
            "name": "AI Tech Fest",
            "total_seats": 100,
            "available_seats": 80
        }

    def find_one_and_update(
        self, query, update, return_document=None
    ):
        if query["_id"] != self.event_id:
            return None

        self.event["total_seats"] += (
            update["$inc"]["total_seats"]
        )

        self.event["available_seats"] += (
            update["$inc"]["available_seats"]
        )

        return self.event.copy()


def test_repository_adds_seats_without_changing_booked_seats():
    collection = FakeEventCollection()
    repository = MongoEventRepository(collection)

    result = repository.add_seats(
        str(collection.event_id),
        50
    )

    assert result["total_seats"] == 150
    assert result["available_seats"] == 130

    booked_seats = (
        result["total_seats"] - result["available_seats"]
    )

    assert booked_seats == 20


def test_repository_returns_none_for_missing_event():
    collection = FakeEventCollection()
    repository = MongoEventRepository(collection)

    result = repository.add_seats(
        str(ObjectId()),
        50
    )

    assert result is None
