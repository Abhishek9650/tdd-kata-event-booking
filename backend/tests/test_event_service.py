
import pytest
from datetime import datetime

from app.services.event_service import EventService


class FakeEventRepository:

    def __init__(self):
        self.events = []

    def create(self, event_data):
        event = event_data.copy()
        event["id"] = str(len(self.events) + 1)
        self.events.append(event)
        return event

    def find_upcoming(self):
        now = datetime.now()

        return [
            event for event in self.events
            if event["date"] > now
        ]

    def search(self, filters):
        results = self.find_upcoming()

        for key in ["name", "venue", "category"]:
            if key in filters:
                results = [
                    event for event in results
                    if filters[key].lower() in event[key].lower()
                ]

        if "start_date" in filters:
            start = datetime.fromisoformat(filters["start_date"])
            results = [
                event for event in results
                if event["date"] >= start
            ]

        if "end_date" in filters:
            end = datetime.fromisoformat(filters["end_date"])
            results = [
                event for event in results
                if event["date"] <= end
            ]

        if "min_price" in filters:
            results = [
                event for event in results
                if event["price"] >= filters["min_price"]
            ]

        if "max_price" in filters:
            results = [
                event for event in results
                if event["price"] <= filters["max_price"]
            ]

        return results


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


def test_list_upcoming_events(event_service):
    admin = {"email": "admin@example.com", "role": "admin"}

    event_service.create_event(
        {
            "name": "Future Concert",
            "venue": "Delhi",
            "category": "Music",
            "date": "2027-01-20T18:00:00",
            "price": 500,
            "total_seats": 100
        },
        admin
    )

    events = event_service.list_upcoming_events()

    assert len(events) == 1
    assert events[0]["name"] == "Future Concert"


def test_search_events_by_name(event_service):
    admin = {"email": "admin@example.com", "role": "admin"}

    event_service.create_event(
        {
            "name": "Rock Concert",
            "venue": "Delhi",
            "category": "Music",
            "date": "2027-01-20T18:00:00",
            "price": 500,
            "total_seats": 100
        },
        admin
    )

    results = event_service.search_events(name="Rock")

    assert len(results) == 1
    assert results[0]["name"] == "Rock Concert"


def test_search_events_by_venue_and_category(event_service):
    admin = {"email": "admin@example.com", "role": "admin"}

    event_service.create_event(
        {
            "name": "Tech Conference",
            "venue": "Delhi",
            "category": "Technology",
            "date": "2027-01-20T18:00:00",
            "price": 800,
            "total_seats": 100
        },
        admin
    )

    results = event_service.search_events(
        venue="Delhi",
        category="Technology"
    )

    assert len(results) == 1


def test_search_events_by_date_and_price_range(event_service):
    admin = {"email": "admin@example.com", "role": "admin"}

    event_service.create_event(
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

    results = event_service.search_events(
        start_date="2027-01-01T00:00:00",
        end_date="2027-01-31T23:59:59",
        min_price=400,
        max_price=600
    )

    assert len(results) == 1
    assert results[0]["price"] == 500
