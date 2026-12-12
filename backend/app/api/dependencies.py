from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from app.db.mongo import get_database
from app.db.user_repository import MongoUserRepository
from app.db.event_repository import MongoEventRepository
from app.services.auth_service import AuthService
from app.services.event_service import EventService
from app.db.booking_repository import MongoBookingRepository
from app.services.booking_service import BookingService

security = HTTPBearer()


def get_auth_service():
    database = get_database()

    users_collection = database["users"]
    users_collection.create_index("email", unique=True)

    user_repository = MongoUserRepository(users_collection)

    return AuthService(user_repository)


def get_event_service():
    database = get_database()

    events_collection = database["events"]
    event_repository = MongoEventRepository(events_collection)

    return EventService(event_repository)


def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    auth_service: AuthService = Depends(get_auth_service)
):
    try:
        return auth_service.get_current_user(credentials.credentials)

    except ValueError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"}
        )


def require_admin(
    current_user: dict = Depends(get_current_user)
):
    if current_user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )

    return current_user

# BOOKING SERVICE 

def get_booking_service():
    database = get_database()

    events_collection = database["events"]
    bookings_collection = database["bookings"]

    booking_repository = MongoBookingRepository(
        events_collection,
        bookings_collection
    )

    return BookingService(booking_repository)