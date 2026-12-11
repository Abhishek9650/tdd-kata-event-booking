
from fastapi import FastAPI

from app.api.routes import auth_routes, event_routes

app = FastAPI(
    title="Event Ticket Booking System",
    description="REST API for event discovery and ticket booking",
    version="1.0.0"
)

app.include_router(
    auth_routes.router,
    prefix="/api/auth",
    tags=["Authentication"]
)

app.include_router(
    event_routes.router,
    prefix="/api",
    tags=["Events"]
)


@app.get("/")
def root():
    return {"message": "Event Ticket Booking API is running"}
