
from datetime import datetime

from fastapi import (
    APIRouter,
    Depends,
    Query,
    HTTPException,
    status
)

from app.schemas.event_schema import (
    EventCreateRequest,
    AddSeatsRequest
)

from app.api.dependencies import (
    get_event_service,
    require_admin
)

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
        raise HTTPException(
            status_code=400,
            detail="Start date cannot be after end date"
        )

    if min_price is not None and max_price is not None:
        if min_price > max_price:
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


@router.post("/events", status_code=status.HTTP_201_CREATED)
def create_event(
    event_data: EventCreateRequest,
    event_service: EventService = Depends(get_event_service),
    current_user: dict = Depends(require_admin)
):
    try:
        return event_service.create_event(
            event_data=event_data.model_dump(),
            current_user=current_user
        )

    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )


@router.put("/events/{event_id}")
def update_event(
    event_id: str,
    event_data: dict,
    event_service: EventService = Depends(get_event_service),
    current_user: dict = Depends(require_admin)
):
    try:
        result = event_service.update_event(
            event_id=event_id,
            event_data=event_data,
            current_user=current_user
        )

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Event not found"
            )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.delete("/events/{event_id}")
def delete_event(
    event_id: str,
    event_service: EventService = Depends(get_event_service),
    current_user: dict = Depends(require_admin)
):
    try:
        deleted = event_service.delete_event(
            event_id=event_id,
            current_user=current_user
        )

        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Event not found"
            )

        return {"message": "Event deleted successfully"}

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )


@router.post("/events/{event_id}/add-seats")
def add_seats(
    event_id: str,
    request: AddSeatsRequest,
    event_service: EventService = Depends(get_event_service),
    current_user: dict = Depends(require_admin)
):
    try:
        result = event_service.add_seats(
            event_id=event_id,
            seats=request.seats,
            current_user=current_user
        )

        if result is None:
            raise HTTPException(
                status_code=404,
                detail="Event not found"
            )

        return result

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
