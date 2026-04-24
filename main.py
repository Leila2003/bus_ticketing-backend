# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import Base, engine
from app.routers import users, routes, buses, bookings, reports

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bus Ticketing & Route Management",
    version="2.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router)
app.include_router(routes.router)
app.include_router(buses.router)
app.include_router(bookings.router)
app.include_router(reports.router)

@app.get("/")
def root():
    return {"message": "Bus Ticketing API v2.0 - Role Based"}