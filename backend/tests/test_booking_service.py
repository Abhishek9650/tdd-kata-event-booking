
from unittest.mock import MagicMock

import pytest

from app.services.booking_service import BookingService


def test_user_can_book_tickets():
    repository = MagicMock()
    repository.create_booking.return_value = {
        "id": "booking123",
        "tickets": 2,
        "status": "confirmed"
    }

    service = BookingService(repository)

    result = service.book_tickets(
        event_id="event123",
        tickets=2,
        current_user={
            "email": "user@example.com",
            "role": "user"
        }
    )

    repository.create_booking.assert_called_once_with(
        "event123",
        2,
        "user@example.com"
    )

    assert result["status"] == "confirmed"


def test_booking_rejects_zero_tickets():
    repository = MagicMock()
    service = BookingService(repository)

    with pytest.raises(ValueError, match="at least 1 ticket"):
        service.book_tickets(
            event_id="event123",
            tickets=0,
            current_user={
                "email": "user@example.com",
                "role": "user"
            }
        )

    repository.create_booking.assert_not_called()


def test_booking_rejects_negative_tickets():
    repository = MagicMock()
    service = BookingService(repository)

    with pytest.raises(ValueError, match="at least 1 ticket"):
        service.book_tickets(
            event_id="event123",
            tickets=-2,
            current_user={
                "email": "user@example.com",
                "role": "user"
            }
        )

    repository.create_booking.assert_not_called()

def test_get_user_bookings_returns_only_current_users_bookings():

    class FakeBookingRepository:
        def get_user_bookings(self, user_email):
            assert user_email == "kunal@example.com"
            return [
                {
                    "event_name": "AI Tech Fest 2027",
                    "tickets": 2,
                    "status": "confirmed"
                }
            ]

    service = BookingService(FakeBookingRepository())

    current_user = {
        "name": "Kunal",
        "email": "kunal@example.com",
        "role": "user"
    }

    bookings = service.get_user_bookings(current_user)

    assert len(bookings) == 1
    assert bookings[0]["event_name"] == "AI Tech Fest 2027"
    assert bookings[0]["tickets"] == 2