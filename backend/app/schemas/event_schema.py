
from datetime import datetime

from pydantic import BaseModel, Field, ConfigDict


class EventCreateRequest(BaseModel):
    name: str = Field(min_length=1, max_length=150)
    venue: str = Field(min_length=1, max_length=200)
    category: str = Field(min_length=1, max_length=100)
    date: datetime
    price: float = Field(ge=0)
    total_seats: int = Field(gt=0)


class EventResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: str | None = None
    name: str
    venue: str
    category: str
    date: datetime
    price: float
    total_seats: int
    available_seats: int


class AddSeatsRequest(BaseModel):
    seats: int = Field(gt=0)
