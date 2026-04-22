from pydantic import BaseModel
from datetime import date
from decimal import Decimal
from typing import List, Optional
from datetime import datetime

# 1. Schema de bază (ce au în comun toate)
class UserBase(BaseModel):
    name: str
    email: str

# 2. Schema pentru CĂND CREEZI un user (nu trimitem ID, îl face baza de date)
class UserCreate(UserBase):
    pass

# 3. Schema pentru CÂND PRIMIM un user (AICI era problema!)
class User(UserBase):
    id_user: int
    
    # Această clasă Config este CRUCIALĂ pentru FastAPI + SQLAlchemy
    class Config:
        from_attributes = True


# 1. Schema de bază pentru Călătorie
class TripBase(BaseModel):
    destination: str
    start_date: date
    end_date: date
    total_budget: Decimal

# 2. Schema pentru când CREĂM o călătorie (avem nevoie de id_user ca să știm a cui e)
class TripCreate(TripBase):
    id_user: int

# 3. Schema finală TRIP (cea care lipsea!)
class Trip(TripBase):
    id_trip: int
    id_user: int

    class Config:
        from_attributes = True

# 1. Structura de bază pentru o activitate
class ActivityBase(BaseModel):
    title: str
    date_and_time: datetime
    location: str
    notes: Optional[str] = None

# 2. Ce trimitem când creăm o activitate
class ActivityCreate(ActivityBase):
    pass # id_trip va fi luat din URL, deci nu e obligatoriu aici,
         # dar depinde cum ai scris ruta în main.py

# 3. Modelul pe care îl returnează API-ul (Cea care lipsea!)
class Activity(ActivityBase):
    id_activity: int
    id_trip: int

    class Config:
        from_attributes = True