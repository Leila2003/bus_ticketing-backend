from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.booking import Booking
from app.models.bus import Bus
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingUpdate


def create_booking(db: Session, data: BookingCreate) -> Booking:
    # Check user exists
    user = db.query(User).filter(User.id == data.user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found.")

    # Check bus exists
    bus = db.query(Bus).filter(Bus.id == data.bus_id).first()
    if not bus:
        raise HTTPException(status_code=404, detail="Bus not found.")

    # Check seat is not already taken on the same bus and same travel date
    already_booked = db.query(Booking).filter(
        Booking.bus_id == data.bus_id,
        Booking.seat_number == data.seat_number,
        Booking.travel_date == data.travel_date
    ).first()
    if already_booked:
        raise HTTPException(
            status_code=400,
            detail=f"Seat {data.seat_number} is already booked on this bus for that date."
        )

    # Check bus has not exceeded capacity
    total_bookings = db.query(Booking).filter(
        Booking.bus_id == data.bus_id,
        Booking.travel_date == data.travel_date
    ).count()
    if total_bookings >= bus.capacity:
        raise HTTPException(status_code=400, detail="This bus is fully booked for that date.")

    booking = Booking(**data.dict())
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


def get_all_bookings(db: Session) -> list[Booking]:
    return db.query(Booking).all()


def get_booking_by_id(db: Session, booking_id: int) -> Booking:
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found.")
    return booking


def get_bookings_by_user(db: Session, user_id: int) -> list[Booking]:
    return db.query(Booking).filter(Booking.user_id == user_id).all()


def update_booking(db: Session, booking_id: int, data: BookingUpdate) -> Booking:
    booking = get_booking_by_id(db, booking_id)
    for field, value in data.dict(exclude_unset=True).items():
        setattr(booking, field, value)
    db.commit()
    db.refresh(booking)
    return booking


def delete_booking(db: Session, booking_id: int) -> dict:
    booking = get_booking_by_id(db, booking_id)
    db.delete(booking)
    db.commit()
    return {"message": f"Booking #{booking.id} has been cancelled."}