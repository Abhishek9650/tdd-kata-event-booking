
from unittest.mock import MagicMock
from bson import ObjectId
from datetime import datetime, timezone
import pytest

from app.db.booking_repository import MongoBookingRepository


def test_create_booking_saves_booking_and_reduces_seats():
    events = MagicMock()
    bookings = MagicMock()

    event_id = ObjectId()

    event = {
        "_id": event_id,
        "name": "Tech Fest",
        "date": datetime(2099, 2, 20, 18, 0, tzinfo=timezone.utc),
        "price": 500,
        "available_seats": 8
    }

    events.find_one_and_update.return_value = event

    repository = MongoBookingRepository(events, bookings)

    result = repository.create_booking(
        str(event_id),
        2,
        "user@example.com"
    )

    events.find_one_and_update.assert_called_once()
    bookings.insert_one.assert_called_once()

    saved_booking = bookings.insert_one.call_args[0][0]

    assert saved_booking["tickets"] == 2
    assert saved_booking["total_price"] == 1000
    assert saved_booking["user_email"] == "user@example.com"
    assert saved_booking["status"] == "confirmed"
    assert result["id"] == str(bookings.insert_one.return_value.inserted_id)


def test_booking_fails_when_event_has_insufficient_seats():
    events = MagicMock()
    bookings = MagicMock()

    event_id = ObjectId()
    events.find_one_and_update.return_value = None

    repository = MongoBookingRepository(events, bookings)

    with pytest.raises(ValueError, match="not enough seats"):
        repository.create_booking(
            str(event_id),
            20,
            "user@example.com"
        )

    bookings.insert_one.assert_not_called()


def test_get_bookings_returns_only_bookings_of_requested_user():
    events = MagicMock()
    bookings = MagicMock()

    booking_id = ObjectId()

    user_bookings = [
        {
            "_id": booking_id,
            "user_email": "user@example.com",
            "event_name": "AI Tech Fest 2027",
            "tickets": 2,
            "total_price": 1000,
            "status": "confirmed"
        }
    ]

    bookings.find.return_value = user_bookings

    repository = MongoBookingRepository(events, bookings)

    result = repository.get_user_bookings("user@example.com")

    bookings.find.assert_called_once_with({
        "user_email": "user@example.com"
    })

    assert len(result) == 1
    assert result[0]["event_name"] == "AI Tech Fest 2027"
    assert result[0]["tickets"] == 2
    assert result[0]["id"] == str(booking_id)


def test_get_bookings_returns_empty_list_when_user_has_no_bookings():
    events = MagicMock()
    bookings = MagicMock()

    bookings.find.return_value = []

    repository = MongoBookingRepository(events, bookings)

    result = repository.get_user_bookings("newuser@example.com")

    assert result == []
