# app/routers/buses.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.bus import BusCreate, BusUpdate, BusResponse, BusAvailableResponse
from app.services import bus_service
from app.auth.auth import get_current_admin, get_current_user

router = APIRouter(prefix="/buses", tags=["Buses"])


# Public — clients browse available buses
@router.get("/available", response_model=list[BusAvailableResponse])
def get_available_buses(db: Session = Depends(get_db)):
    return bus_service.get_available_buses(db)


# Admin only — create bus
@router.post("/", response_model=BusResponse, status_code=201)
def create_bus(
    data: BusCreate,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return bus_service.create_bus(db, data)


# Admin only — list all buses
@router.get("/", response_model=list[BusResponse])
def list_buses(
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return bus_service.get_all_buses(db)


# Admin only — get one bus
@router.get("/{bus_id}", response_model=BusResponse)
def get_bus(
    bus_id: int,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return bus_service.get_bus_by_id(db, bus_id)


# Admin only — update bus
@router.patch("/{bus_id}", response_model=BusResponse)
def update_bus(
    bus_id: int,
    data: BusUpdate,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return bus_service.update_bus(db, bus_id, data)


# Admin only — delete bus
@router.delete("/{bus_id}")
def delete_bus(
    bus_id: int,
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return bus_service.delete_bus(db, bus_id)