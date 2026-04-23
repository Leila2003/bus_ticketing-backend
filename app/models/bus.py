from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Bus(Base):
    __tablename__ = "buses"

    id = Column(Integer, primary_key=True, index=True)
    plate_number = Column(String, unique=True, nullable=False)
    capacity = Column(Integer, nullable=False)  # total seats on the bus
    route_id = Column(Integer, ForeignKey("routes.id"), nullable=False)

    route = relationship("Route", back_populates="buses")
    bookings = relationship("Booking", back_populates="bus")