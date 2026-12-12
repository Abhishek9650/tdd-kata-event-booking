from pydantic import BaseModel, Field


class BookingRequest(BaseModel):
    tickets: int = Field(ge=1)
