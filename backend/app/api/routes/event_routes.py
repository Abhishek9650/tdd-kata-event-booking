
from datetime import datetime

from fastapi import APIRouter, Depends, Query

from app.api.dependencies import get_event_service
from app.services.event_service import EventService

router = APIRouter()


@router.get("/events")
def list_events(
    event_service: EventService = Depends(get_event_service)
):
    return event_service.list_upcoming_events()


@router.get("/events/search")
def search_events(
    name: str | None = None,
    venue: str | None = None,
    category: str | None = None,
    start_date: datetime | None = None,
    end_date: datetime | None = None,
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    event_service: EventService = Depends(get_event_service)
):
    if start_date and end_date and start_date > end_date:
        from fastapi import HTTPException

        raise HTTPException(
            status_code=400,
            detail="Start date cannot be after end date"
        )

    if min_price is not None and max_price is not None:
        if min_price > max_price:
            from fastapi import HTTPException

            raise HTTPException(
                status_code=400,
                detail="Minimum price cannot exceed maximum price"
            )

    return event_service.search_events(
        name=name,
        venue=venue,
        category=category,
        start_date=start_date.isoformat() if start_date else None,
        end_date=end_date.isoformat() if end_date else None,
        min_price=min_price,
        max_price=max_price
    )
