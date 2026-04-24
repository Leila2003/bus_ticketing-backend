# app/models/bus.py
from sqlalchemy import Column, Integer, String, ForeignKey, Time
from sqlalchemy.orm import relationship
from app.database import Base

class Bus(Base):
    __tablename__ = "buses"

    id = Column(Integer, primary_key=True, index=True)
    plate_number = Column(String, unique=True, nullable=False)
    capacity = Column(Integer, nullable=False)
    route_id = Column(Integer, ForeignKey("routes.id"), nullable=False)

    # What time does the bus leave? e.g. 08:30
    departure_time = Column(Time, nullable=False)

    # Is this bus currently running or not?
    # "active" = available for booking
    # "inactive" = hidden from clients
    status = Column(String, default="active", nullable=False)

    route = relationship("Route", back_populates="buses")
    bookings = relationship("Booking", back_populates="bus")