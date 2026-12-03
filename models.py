from sqlalchemy import Boolean, Column, Float, Integer, String

from database import Base


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    price_per_night = Column(Float, index=True)
    bedrooms = Column(Integer, index=True)
    bathrooms = Column(Integer, index=True)
    price = Column(Float, index=True)


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
