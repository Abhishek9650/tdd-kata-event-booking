
from datetime import datetime


class EventService:

    def __init__(self, event_repository):
        self.event_repository = event_repository

    def create_event(self, event_data, current_user):

        if current_user.get("role") != "admin":
            raise ValueError("Admin access required")

        if event_data["price"] < 0:
            raise ValueError("Price cannot be negative")

        if event_data["total_seats"] < 1:
            raise ValueError("At least one seat is required")

        event = event_data.copy()

        event["available_seats"] = event["total_seats"]
        event["created_by"] = current_user["email"]

        if isinstance(event["date"], str):
            event["date"] = datetime.fromisoformat(event["date"])

        return self.event_repository.create(event)

    def list_upcoming_events(self):
        return self.event_repository.find_upcoming()

    def search_events(
        self,
        name=None,
        venue=None,
        category=None,
        start_date=None,
        end_date=None,
        min_price=None,
        max_price=None
    ):
        filters = {}

        if name:
            filters["name"] = name

        if venue:
            filters["venue"] = venue

        if category:
            filters["category"] = category

        if start_date:
            filters["start_date"] = start_date

        if end_date:
            filters["end_date"] = end_date

        if min_price is not None:
            filters["min_price"] = min_price

        if max_price is not None:
            filters["max_price"] = max_price

        return self.event_repository.search(filters)
