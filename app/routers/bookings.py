# app/routers/bookings.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.booking import BookingCreate, BookingUpdate, BookingResponse
from app.services import booking_service
from app.auth.auth import get_current_user, get_current_admin

router = APIRouter(prefix="/bookings", tags=["Bookings"])


# Client — book a seat (uses their own user id from token)
@router.post("/", status_code=201)
def create_booking(
    data: BookingCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return booking_service.create_booking(db, data, current_user.id)


# Admin — see all bookings
@router.get("/")
def list_all_bookings(
    db: Session = Depends(get_db),
    admin=Depends(get_current_admin)
):
    return booking_service.get_all_bookings(db)


# Client — see my own bookings
@router.get("/my-bookings")
def my_bookings(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return booking_service.get_bookings_by_user(db, current_user.id)


# Admin or client — get one booking
@router.get("/{booking_id}")
def get_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return booking_service.get_booking_by_id(db, booking_id)


# Client — update their own booking
@router.patch("/{booking_id}")
def update_booking(
    booking_id: int,
    data: BookingUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return booking_service.update_booking(db, booking_id, data)


# Admin or client — cancel booking
@router.delete("/{booking_id}")
def cancel_booking(
    booking_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    return booking_service.delete_booking(db, booking_id)