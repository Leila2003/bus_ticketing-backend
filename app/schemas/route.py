from pydantic import BaseModel

class RouteCreate(BaseModel):
    origin: str
    destination: str
    distance_km: float
    duration_minutes: int

class RouteUpdate(BaseModel):
    origin: str | None = None
    destination: str | None = None
    distance_km: float | None = None
    duration_minutes: int | None = None

class RouteResponse(BaseModel):
    id: int
    origin: str
    destination: str
    distance_km: float
    duration_minutes: int

    class Config:
        from_attributes = True