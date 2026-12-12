
from unittest.mock import MagicMock

import pytest

from app.services.event_service import EventService


def test_admin_can_delete_event():
    repository = MagicMock()
    repository.delete.return_value = True

    service = EventService(repository)

    result = service.delete_event(
        event_id="123",
        current_user={
            "email": "admin@example.com",
            "role": "admin"
        }
    )

    repository.delete.assert_called_once_with("123")
    assert result is True


def test_regular_user_cannot_delete_event():
    repository = MagicMock()
    service = EventService(repository)

    with pytest.raises(ValueError, match="Admin access required"):
        service.delete_event(
            event_id="123",
            current_user={
                "email": "user@example.com",
                "role": "user"
            }
        )

    repository.delete.assert_not_called()
