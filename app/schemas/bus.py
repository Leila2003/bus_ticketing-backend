# app/schemas/bus.py
from pydantic import BaseModel
from typing import Optional
from datetime import time

class BusCreate(BaseModel):
    plate_number: str
    capacity: int
    route_id: int
    departure_time: time     # e.g. "08:30:00"
    status: Optional[str] = "active"

class BusUpdate(BaseModel):
    plate_number: Optional[str] = None
    capacity: Optional[int] = None
    route_id: Optional[int] = None
    departure_time: Optional[time] = None
    status: Optional[str] = None

class BusResponse(BaseModel):
    id: int
    plate_number: str
    capacity: int
    route_id: int
    departure_time: time
    status: str

    class Config:
        from_attributes = True

# This is what the client sees — includes route info and seats left
class BusAvailableResponse(BaseModel):
    id: int
    plate_number: str
    capacity: int
    seats_left: int          # how many seats are still free
    route_id: int
    departure_time: time
    status: str
    origin: str              # from the route
    destination: str         # from the route

    class Config:
        from_attributes = True