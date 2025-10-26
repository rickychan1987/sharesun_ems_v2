from sqlalchemy.orm import Session
from app.models.leave import Leave
from app.schemas.leave import LeaveCreate

def create_leave(db: Session, leave: LeaveCreate):
    db_leave = Leave(**leave.dict())
    db.add(db_leave)
    db.commit()
    db.refresh(db_leave)
    return db_leave

def get_leaves(db: Session, skip=0, limit=100):
    return db.query(Leave).offset(skip).limit(limit).all()

def update_leave_status(db: Session, leave_id: int, status: str):
    leave = db.query(Leave).filter(Leave.id == leave_id).first()
    if leave:
        leave.status = status
        db.commit()
        db.refresh(leave)
    return leave

def delete_resource(db: Session, resource_id: int):
    db_resource = db.query(Leave).filter(Leave.id == resource_id).first()
    if db_resource:
        db.delete(db_resource)
        db.commit()
    return db_resource
