from sqlalchemy.orm import Session
from fastapi import HTTPException
from app.models.route import Route
from app.schemas.route import RouteCreate, RouteUpdate


def create_route(db: Session, data: RouteCreate) -> Route:
    route = Route(**data.dict())
    db.add(route)
    db.commit()
    db.refresh(route)
    return route


def get_all_routes(db: Session) -> list[Route]:
    return db.query(Route).all()


def get_route_by_id(db: Session, route_id: int) -> Route:
    route = db.query(Route).filter(Route.id == route_id).first()
    if not route:
        raise HTTPException(status_code=404, detail="Route not found.")
    return route


def update_route(db: Session, route_id: int, data: RouteUpdate) -> Route:
    route = get_route_by_id(db, route_id)
    for field, value in data.dict(exclude_unset=True).items():
        setattr(route, field, value)
    db.commit()
    db.refresh(route)
    return route


def delete_route(db: Session, route_id: int) -> dict:
    route = get_route_by_id(db, route_id)
    db.delete(route)
    db.commit()
    return {"message": f"Route {route.origin} → {route.destination} deleted."}