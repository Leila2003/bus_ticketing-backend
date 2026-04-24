# app/services/booking_service.py
from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.booking import Booking
from app.models.bus import Bus
from app.models.user import User
from app.schemas.booking import BookingCreate, BookingUpdate


def create_booking(db: Session, data: BookingCreate, user_id: int) -> Booking:
    # Check bus exists
    bus = db.query(Bus).filter(Bus.id == data.bus_id).first()
    if not bus:
        raise HTTPException(status_code=404, detail="Bus not found.")

    # Check bus is active
    if bus.status != "active":
        raise HTTPException(status_code=400, detail="This bus is not available for booking.")

    # Count existing bookings for this bus
    booked_count = db.query(Booking).filter(
        Booking.bus_id == data.bus_id
    ).count()

    # Block booking if bus is full
    if booked_count >= bus.capacity:
        raise HTTPException(
            status_code=400,
            detail=f"Sorry! This bus is fully booked. No seats left."
        )

    # Check seat is not already taken
    seat_taken = db.query(Booking).filter(
        Booking.bus_id == data.bus_id,
        Booking.seat_number == data.seat_number
    ).first()
    if seat_taken:
        raise HTTPException(
            status_code=400,
            detail=f"Seat {data.seat_number} is already taken. Choose another seat."
        )

    booking = Booking(
        user_id=user_id,
        bus_id=data.bus_id,
        seat_number=data.seat_number,
        travel_date=data.travel_date
    )
    db.add(booking)
    db.commit()
    db.refresh(booking)
    return booking


def get_all_bookings(db: Session) -> list:
    """Admin sees all bookings with user name and bus plate."""
    bookings = db.query(Booking).all()
    result = []
    for b in bookings:
        result.append({
            "id": b.id,
            "user_id": b.user_id,
            "user_name": b.user.name,
            "bus_id": b.bus_id,
            "bus_plate": b.bus.plate_number,
            "seat_number": b.seat_number,
            "travel_date": b.travel_date,
            "created_at": b.created_at,
        })
    return result


def get_booking_by_id(db: Session, booking_id: int) -> Booking:
    booking = db.query(Booking).filter(Booking.id == booking_id).first()
    if not booking:
        raise HTTPException(status_code=404, detail="Booking not found.")
    return booking


def get_bookings_by_user(db: Session, user_id: int) -> list:
    bookings = db.query(Booking).filter(Booking.user_id == user_id).all()
    result = []
    for b in bookings:
        result.append({
            "id": b.id,
            "user_id": b.user_id,
            "user_name": b.user.name,
            "bus_id": b.bus_id,
            "bus_plate": b.bus.plate_number,
            "seat_number": b.seat_number,
            "travel_date": b.travel_date,
            "created_at": b.created_at,
            "origin": b.bus.route.origin,
            "destination": b.bus.route.destination,
            "departure_time": b.bus.departure_time,
        })
    return result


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
    return {"message": f"Booking #{booking_id} cancelled."}