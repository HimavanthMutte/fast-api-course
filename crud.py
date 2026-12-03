from sqlalchemy.orm import Session

import models


def get_rooms(db: Session, limit: int = 10, skip: int = 0):
    return db.query(models.Room).offset(skip).limit(limit).all()


def get_room_by_id(db: Session, room_id: int):
    return db.query(models.Room).filter(models.Room.id == room_id).first()
