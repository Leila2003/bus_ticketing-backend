from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas.booking import BookingCreate, BookingUpdate, BookingResponse
from app.services import booking_service

router = APIRouter(prefix="/bookings", tags=["Bookings"])


@router.post("/", response_model=BookingResponse, status_code=201)
def create_booking(data: BookingCreate, db: Session = Depends(get_db)):
    return booking_service.create_booking(db, data)


@router.get("/", response_model=list[BookingResponse])
def list_bookings(db: Session = Depends(get_db)):
    return booking_service.get_all_bookings(db)


@router.get("/user/{user_id}", response_model=list[BookingResponse])
def get_user_bookings(user_id: int, db: Session = Depends(get_db)):
    return booking_service.get_bookings_by_user(db, user_id)


@router.get("/{booking_id}", response_model=BookingResponse)
def get_booking(booking_id: int, db: Session = Depends(get_db)):
    return booking_service.get_booking_by_id(db, booking_id)


@router.patch("/{booking_id}", response_model=BookingResponse)
def update_booking(booking_id: int, data: BookingUpdate, db: Session = Depends(get_db)):
    return booking_service.update_booking(db, booking_id, data)


@router.delete("/{booking_id}")
def cancel_booking(booking_id: int, db: Session = Depends(get_db)):
    return booking_service.delete_booking(db, booking_id)