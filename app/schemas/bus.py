from pydantic import BaseModel
from app.schemas.route import RouteResponse

class BusCreate(BaseModel):
    plate_number: str
    capacity: int
    route_id: int

class BusUpdate(BaseModel):
    plate_number: str | None = None
    capacity: int | None = None
    route_id: int | None = None

class BusResponse(BaseModel):
    id: int
    plate_number: str
    capacity: int
    route_id: int

    class Config:
        from_attributes = True