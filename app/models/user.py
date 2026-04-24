# app/models/user.py
from sqlalchemy import Column, Integer, String, Boolean, text   # ← add "text" here
from sqlalchemy.orm import relationship
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)

    # ← THIS IS THE ONLY LINE THAT CHANGED
    is_active = Column(Boolean, server_default=text("true"), nullable=False)

    role = Column(String, default="client", nullable=False)

    bookings = relationship("Booking", back_populates="user")