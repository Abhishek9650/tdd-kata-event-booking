
from datetime import datetime

from app.db.event_repository import MongoEventRepository


class FakeCollection:

    def __init__(self):
        self.last_query = None
        self.documents = [
            {
                "_id": "1",
                "name": "Rock Concert",
                "venue": "Delhi",
                "category": "Music",
                "date": datetime(2027, 1, 20, 18, 0),
                "price": 500
            }
        ]

    def find(self, query):
        self.last_query = query
        return self.documents


def test_find_upcoming_events():
    collection = FakeCollection()
    repository = MongoEventRepository(collection)

    events = repository.find_upcoming()

    assert len(events) == 1
    assert "date" in collection.last_query
    assert "$gt" in collection.last_query["date"]


def test_search_events_by_name():
    collection = FakeCollection()
    repository = MongoEventRepository(collection)

    repository.search({"name": "Rock"})

    assert collection.last_query["name"]["$regex"] == "Rock"
    assert collection.last_query["name"]["$options"] == "i"


def test_search_events_by_venue_and_category():
    collection = FakeCollection()
    repository = MongoEventRepository(collection)

    repository.search({
        "venue": "Delhi",
        "category": "Music"
    })

    assert collection.last_query["venue"]["$regex"] == "Delhi"
    assert collection.last_query["category"]["$regex"] == "Music"


def test_search_events_by_date_and_price_range():
    collection = FakeCollection()
    repository = MongoEventRepository(collection)

    repository.search({
        "start_date": "2027-01-01T00:00:00",
        "end_date": "2027-01-31T23:59:59",
        "min_price": 400,
        "max_price": 600
    })

    assert collection.last_query["date"]["$gte"] == datetime(2027, 1, 1)
    assert collection.last_query["date"]["$lte"] == datetime(2027, 1, 31, 23, 59, 59)
    assert collection.last_query["price"]["$gte"] == 400
    assert collection.last_query["price"]["$lte"] == 600
