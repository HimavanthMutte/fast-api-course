from pydantic import BaseModel, Field


class CreateRoom(BaseModel):
    name: str
    price_per_night: float
    bedrooms: int
    bathrooms: int
    price: float


class GetRoomResponse(BaseModel):
    id: int
    name: str
    price_per_night: float
    bedrooms: int
    bathrooms: int
    price: float

    class Config:
        from_attributes = True
