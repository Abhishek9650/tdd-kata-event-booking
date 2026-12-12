
from fastapi import APIRouter, Depends, HTTPException, status

from app.api.dependencies import (
    get_booking_service,
    get_current_user
)
from app.schemas.booking_schema import BookingRequest
from app.services.booking_service import BookingService


router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("/events/{event_id}/book", status_code=status.HTTP_201_CREATED)
def book_tickets(
    event_id: str,
    booking_data: BookingRequest,
    current_user: dict = Depends(get_current_user),
    booking_service: BookingService = Depends(get_booking_service)
):
    try:
        return booking_service.book_tickets(
            event_id,
            booking_data.tickets,
            current_user
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )

@router.get("/me")
def get_my_bookings(
    current_user: dict = Depends(get_current_user),
    booking_service: BookingService = Depends(get_booking_service)
):
    return booking_service.get_user_bookings(current_user)

@router.patch("/{booking_id}/cancel")
def cancel_booking(
    booking_id: str,
    current_user: dict = Depends(get_current_user),
    booking_service: BookingService = Depends(get_booking_service)
):
    try:
        return booking_service.cancel_booking(
            booking_id,
            current_user
        )
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )