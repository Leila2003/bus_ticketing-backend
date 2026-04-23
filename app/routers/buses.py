from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.bus import BusCreate, BusUpdate, BusResponse
from app.services import bus_service

router = APIRouter(prefix="/buses", tags=["Buses"])


@router.post("/", response_model=BusResponse, status_code=201)
def create_bus(data: BusCreate, db: Session = Depends(get_db)):
    return bus_service.create_bus(db, data)


@router.get("/", response_model=list[BusResponse])
def list_buses(db: Session = Depends(get_db)):
    return bus_service.get_all_buses(db)


@router.get("/{bus_id}", response_model=BusResponse)
def get_bus(bus_id: int, db: Session = Depends(get_db)):
    return bus_service.get_bus_by_id(db, bus_id)


@router.patch("/{bus_id}", response_model=BusResponse)
def update_bus(bus_id: int, data: BusUpdate, db: Session = Depends(get_db)):
    return bus_service.update_bus(db, bus_id, data)


@router.delete("/{bus_id}")
def delete_bus(bus_id: int, db: Session = Depends(get_db)):
    return bus_service.delete_bus(db, bus_id)