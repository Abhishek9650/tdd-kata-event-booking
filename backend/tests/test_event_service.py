
import pytest
from app.services.event_service import EventService


class FakeEventRepository:

    def __init__(self):
        self.events = []

    def create(self, event_data):
        event = event_data.copy()
        event["id"] = str(len(self.events) + 1)
        self.events.append(event)
        return event


@pytest.fixture
def event_service():
    return EventService(FakeEventRepository())


def test_admin_can_create_event(event_service):
    admin = {"email": "admin@example.com", "role": "admin"}

    event = event_service.create_event(
        {
            "name": "Music Festival",
            "venue": "Delhi",
            "category": "Music",
            "date": "2027-01-20T18:00:00",
            "price": 500,
            "total_seats": 100
        },
        admin
    )

    assert event["name"] == "Music Festival"
    assert event["available_seats"] == 100


def test_regular_user_cannot_create_event(event_service):
    user = {"email": "user@example.com", "role": "user"}

    with pytest.raises(ValueError, match="Admin access required"):
        event_service.create_event(
            {
                "name": "Music Festival",
                "venue": "Delhi",
                "category": "Music",
                "date": "2027-01-20T18:00:00",
                "price": 500,
                "total_seats": 100
            },
            user
        )


def test_event_price_cannot_be_negative(event_service):
    admin = {"email": "admin@example.com", "role": "admin"}

    with pytest.raises(ValueError, match="Price cannot be negative"):
        event_service.create_event(
            {
                "name": "Music Festival",
                "venue": "Delhi",
                "category": "Music",
                "date": "2027-01-20T18:00:00",
                "price": -100,
                "total_seats": 100
            },
            admin
        )


def test_event_must_have_at_least_one_seat(event_service):
    admin = {"email": "admin@example.com", "role": "admin"}

    with pytest.raises(ValueError, match="At least one seat is required"):
        event_service.create_event(
            {
                "name": "Music Festival",
                "venue": "Delhi",
                "category": "Music",
                "date": "2027-01-20T18:00:00",
                "price": 500,
                "total_seats": 0
            },
            admin
        )
