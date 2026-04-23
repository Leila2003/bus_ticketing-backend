from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.bus import Bus
from app.models.route import Route
from app.schemas.bus import BusCreate, BusUpdate


def create_bus(db: Session, data: BusCreate) -> Bus:
    # Make sure the route exists before assigning the bus
    route = db.query(Route).filter(Route.id == data.route_id).first()
    if not route:
        raise HTTPException(status_code=404, detail="Route not found. Assign the bus to a valid route.")

    existing = db.query(Bus).filter(Bus.plate_number == data.plate_number).first()
    if existing:
        raise HTTPException(status_code=400, detail="A bus with this plate number already exists.")

    bus = Bus(**data.dict())
    db.add(bus)
    db.commit()
    db.refresh(bus)
    return bus


def get_all_buses(db: Session) -> list[Bus]:
    return db.query(Bus).all()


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
    return {"message": f"Bus {bus.plate_number} has been deleted."}