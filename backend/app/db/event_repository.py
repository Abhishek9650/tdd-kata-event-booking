
from datetime import datetime

from bson import ObjectId
from pymongo import ReturnDocument


class MongoEventRepository:

    def __init__(self, collection):
        self.collection = collection

    def create(self, event_data):
        event_to_insert = event_data.copy()

        result = self.collection.insert_one(event_to_insert)

        saved_event = event_data.copy()
        saved_event["_id"] = result.inserted_id

        return self._serialize_event(saved_event)

    def update(self, event_id, event_data):
        object_id = ObjectId(event_id)

        existing_event = self.collection.find_one({
            "_id": object_id
        })

        if not existing_event:
            return None

        update_data = event_data.copy()

        # Adjust available seats when total seats change
        if "total_seats" in update_data:
            old_total = existing_event["total_seats"]
            old_available = existing_event["available_seats"]

            booked_seats = old_total - old_available
            new_total = update_data["total_seats"]

            if new_total < booked_seats:
                raise ValueError(
                    "Total seats cannot be less than "
                    "already booked seats"
                )

            update_data["available_seats"] = (
                new_total - booked_seats
            )

        self.collection.update_one(
            {"_id": object_id},
            {"$set": update_data}
        )

        updated_event = self.collection.find_one({
            "_id": object_id
        })

        if not updated_event:
            return None

        return self._serialize_event(updated_event)

    def add_seats(self, event_id, seats):
        object_id = ObjectId(event_id)

        updated_event = self.collection.find_one_and_update(
            {"_id": object_id},
            {
                "$inc": {
                    "total_seats": seats,
                    "available_seats": seats
                }
            },
            return_document=ReturnDocument.AFTER
        )

        if not updated_event:
            return None

        return self._serialize_event(updated_event)

    def delete(self, event_id):
        object_id = ObjectId(event_id)

        result = self.collection.delete_one({
            "_id": object_id
        })

        return result.deleted_count == 1

    def find_upcoming(self):
        now = datetime.now()

        events = self.collection.find({
            "date": {"$gt": now}
        })

        return [
            self._serialize_event(event)
            for event in events
        ]

    def search(self, filters):
        query = {
            "date": {"$gt": datetime.now()}
        }

        for key in ["name", "venue", "category"]:
            if key in filters:
                query[key] = {
                    "$regex": filters[key],
                    "$options": "i"
                }

        if "start_date" in filters:
            start = filters["start_date"]

            if isinstance(start, str):
                start = datetime.fromisoformat(start)

            query["date"]["$gte"] = start

        if "end_date" in filters:
            end = filters["end_date"]

            if isinstance(end, str):
                end = datetime.fromisoformat(end)

            query["date"]["$lte"] = end

        if "min_price" in filters or "max_price" in filters:
            query["price"] = {}

            if "min_price" in filters:
                query["price"]["$gte"] = filters["min_price"]

            if "max_price" in filters:
                query["price"]["$lte"] = filters["max_price"]

        events = self.collection.find(query)

        return [
            self._serialize_event(event)
            for event in events
        ]

    @staticmethod
    def _serialize_event(event):
        event = event.copy()
        event["id"] = str(event.pop("_id", ""))
        return event
