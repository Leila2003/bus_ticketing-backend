# app/services/report_service.py
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.models.booking import Booking
from app.models.bus import Bus
from app.models.user import User
from app.models.route import Route


def get_reports(db: Session) -> dict:
    # Count totals
    total_users = db.query(User).count()
    total_routes = db.query(Route).count()
    total_buses = db.query(Bus).count()
    total_bookings = db.query(Booking).count()

    # Most booked routes — group bookings by route
    most_booked = (
        db.query(
            Route.origin,
            Route.destination,
            func.count(Booking.id).label("total_bookings")
        )
        .join(Bus, Bus.route_id == Route.id)
        .join(Booking, Booking.bus_id == Bus.id)
        .group_by(Route.id)
        .order_by(func.count(Booking.id).desc())
        .limit(5)
        .all()
    )

    # Buses with most bookings
    busiest_buses = (
        db.query(
            Bus.plate_number,
            Bus.capacity,
            func.count(Booking.id).label("total_bookings")
        )
        .join(Booking, Booking.bus_id == Bus.id)
        .group_by(Bus.id)
        .order_by(func.count(Booking.id).desc())
        .limit(5)
        .all()
    )

    return {
        "totals": {
            "users": total_users,
            "routes": total_routes,
            "buses": total_buses,
            "bookings": total_bookings,
        },
        "most_booked_routes": [
            {
                "origin": r.origin,
                "destination": r.destination,
                "total_bookings": r.total_bookings
            }
            for r in most_booked
        ],
        "busiest_buses": [
            {
                "plate_number": b.plate_number,
                "capacity": b.capacity,
                "total_bookings": b.total_bookings
            }
            for b in busiest_buses
        ]
    }