# app/services/bus_service.py
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.bus import Bus
from app.models.route import Route
from app.models.booking import Booking
from app.schemas.bus import BusCreate, BusUpdate


def create_bus(db: Session, data: BusCreate) -> Bus:
    route = db.query(Route).filter(Route.id == data.route_id).first()
    if not route:
        raise HTTPException(status_code=404, detail="Route not found.")
    existing = db.query(Bus).filter(Bus.plate_number == data.plate_number).first()
    if existing:
        raise HTTPException(status_code=400, detail="Bus with this plate already exists.")
    bus = Bus(**data.dict())
    db.add(bus)
    db.commit()
    db.refresh(bus)
    return bus


def get_all_buses(db: Session) -> list[Bus]:
    return db.query(Bus).all()


def get_available_buses(db: Session) -> list[dict]:
    """
    Returns only active buses with seats_left count,
    origin and destination from their route.
    This is what clients see.
    """
    buses = db.query(Bus).filter(Bus.status == "active").all()
    result = []
    for bus in buses:
        # Count how many seats are already booked on this bus
        booked_count = db.query(Booking).filter(
            Booking.bus_id == bus.id
        ).count()
        seats_left = bus.capacity - booked_count
        result.append({
            "id": bus.id,
            "plate_number": bus.plate_number,
            "capacity": bus.capacity,
            "seats_left": seats_left,
            "route_id": bus.route_id,
            "departure_time": bus.departure_time,
            "status": bus.status,
            "origin": bus.route.origin,
            "destination": bus.route.destination,
        })
    return result


def get_bus_by_id(db: Session, bus_id: int) -> Bus:
    bus = db.query(Bus).filter(Bus.id == bus_id).first()
    if not bus:
        raise HTTPException(status_code=404, detail="Bus not found.")
    return bus


def update_bus(db: Session, bus_id: int, data: BusUpdate) -> Bus:
    bus = get_bus_by_id(db, bus_id)
    for field, value in data.dict(exclude_unset=True).items():
        setattr(bus, field, value)
    db.commit()
    db.refresh(bus)
    return bus


def delete_bus(db: Session, bus_id: int) -> dict:
    bus = get_bus_by_id(db, bus_id)
    db.delete(bus)
    db.commit()
    return {"message": f"Bus {bus.plate_number} deleted."}