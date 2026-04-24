# app/schemas/booking.py
from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class BookingCreate(BaseModel):
    bus_id: int
    seat_number: str
    travel_date: datetime

class BookingUpdate(BaseModel):
    seat_number: Optional[str] = None
    travel_date: Optional[datetime] = None

class BookingResponse(BaseModel):
    id: int
    user_id: int
    bus_id: int
    seat_number: str
    travel_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True

# Richer response for admin — shows user name and bus plate
class BookingDetailResponse(BaseModel):
    id: int
    user_id: int
    user_name: str
    bus_id: int
    bus_plate: str
    seat_number: str
    travel_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True