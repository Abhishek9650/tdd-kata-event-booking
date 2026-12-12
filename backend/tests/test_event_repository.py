from datetime import datetime
from unittest.mock import MagicMock
from bson import ObjectId
from app.db.event_repository import MongoEventRepository
from unittest.mock import MagicMock
from bson import ObjectId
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

def test_create_event_inserts_into_database():
    collection = MagicMock()
    inserted_id = ObjectId()

    collection.insert_one.return_value.inserted_id = inserted_id

    repository = MongoEventRepository(collection)

    event_data = {
        "name": "Music Festival",
        "venue": "Delhi",
        "category": "Music",
        "price": 500,
        "total_seats": 100,
        "available_seats": 100
    }

    result = repository.create(event_data)

    collection.insert_one.assert_called_once_with(event_data)
    assert result["id"] == str(inserted_id)
    assert result["name"] == "Music Festival"

def test_update_event_updates_database():
    collection = MagicMock()
    event_id = ObjectId()

    updated_event = {
        "_id": event_id,
        "name": "Updated Tech Fest",
        "venue": "Delhi",
        "category": "Technology",
        "price": 700,
        "total_seats": 150,
        "available_seats": 150
    }

    collection.find_one.return_value = updated_event

    repository = MongoEventRepository(collection)

    result = repository.update(
        str(event_id),
        {
            "name": "Updated Tech Fest",
            "price": 700
        }
    )

    collection.update_one.assert_called_once_with(
        {"_id": event_id},
        {"$set": {
            "name": "Updated Tech Fest",
            "price": 700
        }}
    )

    assert result["id"] == str(event_id)
    assert result["name"] == "Updated Tech Fest"

def test_delete_event_from_database():
    collection = MagicMock()

    collection.delete_one.return_value.deleted_count = 1

    repository = MongoEventRepository(collection)

    event_id = ObjectId()

    result = repository.delete(str(event_id))

    collection.delete_one.assert_called_once_with({
        "_id": event_id
    })

    assert result is True

def test_create_event_rejects_duplicate_event_code():
    collection = MagicMock()
    collection.insert_one.side_effect = Exception(
        "Duplicate event code"
    )

    repository = MongoEventRepository(collection)

    event_data = {
        "event_code": "EVT001",
        "name": "Music Festival",
        "venue": "Delhi",
        "category": "Music",
        "price": 500,
        "total_seats": 100,
        "available_seats": 100
    }

    try:
        repository.create(event_data)
        assert False, "Expected duplicate event code error"
    except Exception as error:
        assert str(error) == "Duplicate event code"