
from datetime import datetime, timezone

from bson import ObjectId
from pymongo import ReturnDocument


class MongoBookingRepository:

    def __init__(self, events_collection, bookings_collection):
        self.events_collection = events_collection
        self.bookings_collection = bookings_collection

    def create_booking(self, event_id, tickets, user_email):

        # Validate MongoDB event ID
        try:
            object_id = ObjectId(event_id)
        except Exception:
            raise ValueError("Event not found")

        now = datetime.now(timezone.utc)

        # Atomically reserve seats for the booking
        event = self.events_collection.find_one_and_update(
            {
                "_id": object_id,
                "date": {"$gt": now},
                "available_seats": {"$gte": tickets}
            },
            {
                "$inc": {"available_seats": -tickets}
            },
            return_document=ReturnDocument.BEFORE
        )

        if not event:
            raise ValueError(
                "Event not found or past event or not enough seats available"
            )

        # Create booking record
        booking = {
            "user_email": user_email,
            "event_id": str(event["_id"]),
            "event_name": event["name"],
            "tickets": tickets,
            "total_price": event["price"] * tickets,
            "booking_date": now,
            "status": "confirmed"
        }

        try:
            result = self.bookings_collection.insert_one(booking)

        except Exception:
            # Restore seats if saving the booking fails
            self.events_collection.update_one(
                {"_id": object_id},
                {"$inc": {"available_seats": tickets}}
            )
            raise

        # Convert MongoDB ID into a JSON-compatible string
        booking["id"] = str(result.inserted_id)
        booking.pop("_id", None)

        return booking

    def get_user_bookings(self, user_email):

        bookings = self.bookings_collection.find({
            "user_email": user_email
        })

        result = []

        for booking in bookings:
            booking["id"] = str(booking.pop("_id", ""))
            result.append(booking)

        return result

    def cancel_booking(self, booking_id, user_email):

        # Validate booking ID
        try:
            object_id = ObjectId(booking_id)
        except Exception:
            raise ValueError("Booking not found")

        # Find booking belonging to the logged-in user
        booking = self.bookings_collection.find_one({
            "_id": object_id,
            "user_email": user_email
        })

        if not booking:
            raise ValueError("Booking not found")

        if booking["status"] == "cancelled":
            raise ValueError("Booking already cancelled")

        # Find associated event
        try:
            event_object_id = ObjectId(booking["event_id"])
        except Exception:
            raise ValueError("Event not found")

        event = self.events_collection.find_one({
            "_id": event_object_id
        })

        if not event:
            raise ValueError("Event not found")

        # Fix timezone mismatch:
        # MongoDB commonly returns naive UTC datetimes.
        event_date = event["date"]

        if event_date.tzinfo is None:
            event_date = event_date.replace(tzinfo=timezone.utc)

        # Cancellation is allowed only before the event starts
        if event_date <= datetime.now(timezone.utc):
            raise ValueError("Cannot cancel after event starts")

        # Atomically change confirmed to cancelled.
        # This prevents the same booking from being cancelled twice.
        result = self.bookings_collection.update_one(
            {
                "_id": object_id,
                "user_email": user_email,
                "status": "confirmed"
            },
            {
                "$set": {"status": "cancelled"}
            }
        )

        if result.modified_count != 1:
            raise ValueError("Booking already cancelled")

        # Return the cancelled tickets to available seats
        self.events_collection.update_one(
            {"_id": event_object_id},
            {
                "$inc": {
                    "available_seats": booking["tickets"]
                }
            }
        )

        # Return updated booking
        booking["status"] = "cancelled"
        booking["id"] = str(booking.pop("_id"))

        return booking
