
import pytest

from app.services.event_service import EventService


class FakeEventRepository:

    def __init__(self):
        self.updated_event = None
        self.updated_id = None

    def update(self, event_id, event_data):
        self.updated_id = event_id
        self.updated_event = event_data

        return {
            "id": event_id,
            **event_data
        }


@pytest.fixture
def event_service():
    repository = FakeEventRepository()
    return EventService(repository), repository


def test_admin_can_update_event(event_service):
    service, repository = event_service

    event_data = {
        "name": "Updated Tech Fest",
        "venue": "Delhi",
        "category": "Technology",
        "price": 700,
        "total_seats": 150
    }

    admin = {
        "email": "admin@example.com",
        "role": "admin"
    }

    result = service.update_event(
        event_id="event123",
        event_data=event_data,
        current_user=admin
    )

    assert result["name"] == "Updated Tech Fest"
    assert repository.updated_id == "event123"
    assert repository.updated_event["price"] == 700


def test_regular_user_cannot_update_event(event_service):
    service, repository = event_service

    user = {
        "email": "user@example.com",
        "role": "user"
    }

    with pytest.raises(ValueError, match="Admin access required"):
        service.update_event(
            event_id="event123",
            event_data={"name": "Unauthorized Update"},
            current_user=user
        )

    assert repository.updated_event is None
