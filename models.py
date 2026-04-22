from sqlalchemy import Column, Integer, String, ForeignKey, Date, Numeric, DateTime
from sqlalchemy.orm import relationship
from database import Base

class User(Base):
    __tablename__ = "users"
    id_user = Column(Integer, primary_key=True, index=True)
    name = Column(String(30), nullable=False)
    email = Column(String(30), nullable=False, unique=True)
    trips = relationship("Trip", back_populates="owner")

class Trip(Base):
    __tablename__ = "trips"
    id_trip = Column(Integer, primary_key=True, index=True)
    id_user = Column(Integer, ForeignKey("users.id_user"), nullable=False)
    destination = Column(String(100), nullable=False)
    start_date = Column(Date, nullable=False)
    end_date = Column(Date, nullable=False)
    total_budget = Column(Numeric(10, 2), nullable=False) # Am schimbat aici în Numeric
    owner = relationship("User", back_populates="trips")
    activities = relationship("Activity", back_populates="trip")

class Activity(Base):
    __tablename__ = "activities"
    id_activity = Column(Integer, primary_key=True, index=True)
    id_trip = Column(Integer, ForeignKey("trips.id_trip"), nullable=False)
    title = Column(String(150), nullable=False)
    date_and_time = Column(DateTime, nullable=False)
    location = Column(String(100), nullable=False)
    notes = Column(String(200))
    trip = relationship("Trip", back_populates="activities")