from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.position import PositionCreate, Position, PositionUpdate
from app.crud.position import (
    create_Position, 
    get_Positions, 
    get_Position_by_id, 
    update_Position, 
    delete_Position
)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Position)
def add_Position(position: PositionCreate, db: Session = Depends(get_db)):
    return create_Position(db, position)

@router.get("/", response_model=list[Position])
def list_positions(db: Session = Depends(get_db)):
    return get_Positions(db)

@router.get("/{Position_id}", response_model=Position)
def get_Position(Position_id: int, db: Session = Depends(get_db)):
    db_Position = get_Position_by_id(db, Position_id)
    if not db_Position:
        raise HTTPException(status_code=404, detail="Position not found")
    return db_Position

@router.put("/{Position_id}", response_model=Position)
def update_Position_route(Position_id: int, Position_update: PositionUpdate, db: Session = Depends(get_db)):
    updated = update_Position(db, Position_id, Position_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Position not found")
    return updated

@router.delete("/{Position_id}", response_model=Position)
def delete_Position_route(Position_id: int, db: Session = Depends(get_db)):
    deleted = delete_Position(db, Position_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Position not found")
    return deleted