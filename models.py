from sqlmodel import Field, SQLModel


class Rooms(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str = Field()
    price_per_night: float = Field()
    bedrooms: int = Field()
    bathrooms: int = Field()
