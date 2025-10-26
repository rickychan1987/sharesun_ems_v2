from sqlalchemy.orm import Session
from app.models.position import Position
from app.schemas.position import PositionCreate, PositionUpdate

def create_Position(db: Session, position: PositionCreate):
    db_position = Position(**position.dict())
    db.add(db_position)
    db.commit()
    db.refresh(db_position)
    return db_position

def get_Positions(db: Session, skip=0, limit=100):
    return db.query(Position).offset(skip).limit(limit).all()

def get_Position_by_id(db: Session, Position_id: int):
    return db.query(Position).filter(Position.id == Position_id).first()

def update_Position(db: Session, Position_id: int, Position_update: PositionUpdate):
    db_Position = db.query(Position).filter(Position.id == Position_id).first()
    if db_Position:
        for key, value in Position_update.dict(exclude_unset=True).items():
            setattr(db_Position, key, value)
        db.commit()
        db.refresh(db_Position)
    return db_Position

def delete_Position(db: Session, Position_id: int):
    db_Position = db.query(Position).filter(Position.id == Position_id).first()
    if db_Position:
        db.delete(db_Position)
        db.commit()
    return db_Position