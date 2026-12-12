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

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Authentication routes
app.include_router(
    auth_routes.router,
    prefix="/api/auth",
    tags=["Authentication"]
)

# Event routes
app.include_router(
    event_routes.router,
    prefix="/api",
    tags=["Events"]
)

# Booking routes
app.include_router(
    booking_routes.router,
    prefix="/api",
    tags=["Bookings"]
)


@app.get("/")
def root():
    return {"message": "Event Ticket Booking API is running"}
