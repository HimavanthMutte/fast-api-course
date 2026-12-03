from sqlalchemy.orm import Session

import models


def get_rooms(
    db: Session,
    limit: int = 10,
    skip: int = 0,
    search: str | None = None,
    max_price: float | None = None,
):
    query = db.query(models.Room)
    if search:
        query = query.filter(models.Room.name.contains(search))
    if max_price is not None:
        query = query.filter(models.Room.price <= max_price)
    return query.offset(skip).limit(limit).all()


def get_room_by_id(db: Session, room_id: int):
    return db.query(models.Room).filter(models.Room.id == room_id).first()
