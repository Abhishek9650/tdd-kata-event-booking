
from datetime import datetime

from bson import ObjectId


class MongoEventRepository:

    def __init__(self, collection):
        self.collection = collection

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
        event["id"] = str(event.pop("_id", ""))
        return event
