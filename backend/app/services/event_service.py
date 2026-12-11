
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
