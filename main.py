from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import models
import schemas
from database import engine, get_db


models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Asistent Vacanțe API")

# --- RUTE UTILIZATORI ---

@app.post("/users/", response_model=schemas.User)
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.email == user.email).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Email deja înregistrat")
    new_user = models.User(name=user.name, email=user.email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

# --- RUTE CĂLĂTORII ---

@app.post("/trips/", response_model=schemas.Trip)
def create_trip(trip: schemas.TripCreate, db: Session = Depends(get_db)):
    new_trip = models.Trip(
        id_user=trip.id_user,
        destination=trip.destination,
        start_date=trip.start_date,
        end_date=trip.end_date,
        total_budget=trip.total_budget
    )
    db.add(new_trip)
    db.commit()
    db.refresh(new_trip)
    return new_trip

@app.get("/users/{user_id}/trips", response_model=List[schemas.Trip])
def get_user_trips(user_id: int, db: Session = Depends(get_db)):
    trips = db.query(models.Trip).filter(models.Trip.id_user == user_id).all()
    return trips

# --- RUTE BUGET ȘI ACTIVITĂȚI ---

@app.post("/trips/{trip_id}/activities/", response_model=schemas.Activity)
def add_activity(trip_id: int, activity: schemas.ActivityCreate, db: Session = Depends(get_db)):
    new_activity = models.Activity(**activity.dict(), id_trip=trip_id)
    db.add(new_activity)
    db.commit()
    db.refresh(new_activity)
    return new_activity