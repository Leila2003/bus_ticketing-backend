from fastapi import FastAPI
from app.database import Base, engine
from app.routers import users, routes, buses, bookings

# This line reads all your models and creates the tables in the database automatically
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bus Ticketing & Route Management",
    description="Book bus seats, manage routes and buses.",
    version="1.0.0"
)

app.include_router(users.router)
app.include_router(routes.router)
app.include_router(buses.router)
app.include_router(bookings.router)


@app.get("/")
def root():
    return {"message": "Welcome to the Bus Ticketing API. Visit /docs to explore."}