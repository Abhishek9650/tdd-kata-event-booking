
import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import (
    auth_routes,
    event_routes,
    booking_routes
)

app = FastAPI(
    title="Event Ticket Booking System",
    description="REST API for event discovery and ticket booking",
    version="1.0.0"
)

frontend_urls = os.getenv(
    "FRONTEND_URL",
    "http://localhost:5173"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        url.strip().rstrip("/")
        for url in frontend_urls
        if url.strip()
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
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

app.include_router(
    booking_routes.router,
    prefix="/api",
    tags=["Bookings"]
)


@app.get("/")
def root():
    return {
        "message": "Event Ticket Booking API is running"
    }
