from pydantic import BaseModel
from datetime import datetime

class BookingCreate(BaseModel):
    user_id: int
    bus_id: int
    seat_number: str
    travel_date: datetime

class BookingUpdate(BaseModel):
    seat_number: str | None = None
    travel_date: datetime | None = None

class BookingResponse(BaseModel):
    id: int
    user_id: int
    bus_id: int
    seat_number: str
    travel_date: datetime
    created_at: datetime

    class Config:
        from_attributes = True