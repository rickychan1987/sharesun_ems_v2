from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.leave import LeaveCreate, Leave
from app.crud.leave import create_leave, get_leaves, update_leave_status, delete_resource

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Leave)
def add_leave(leave: LeaveCreate, db: Session = Depends(get_db)):
    return create_leave(db, leave)

@router.get("/", response_model=list[Leave])
def list_leaves(db: Session = Depends(get_db)):
    return get_leaves(db)

@router.patch("/{leave_id}/status", response_model=Leave)
def change_leave_status(leave_id: int, status: str, db: Session = Depends(get_db)):
    return update_leave_status(db, leave_id, status)

@router.delete("/{leave_id}", response_model=Leave)
def delete_resource_route(resource_id: int, db: Session = Depends(get_db)):
    deleted = delete_resource(db, resource_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Resource not found")
    return deleted
