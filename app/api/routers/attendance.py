from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.attendance import AttendanceCreate, Attendance, AttendanceUpdate
from app.crud.attendance import (
    create_attendance, 
    get_attendance,
    get_attendance_by_id,
    update_attendance,
    delete_attendance
)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Attendance)
def add_attendance(att: AttendanceCreate, db: Session = Depends(get_db)):
    return create_attendance(db, att)

@router.get("/", response_model=list[Attendance])
def list_attendance(db: Session = Depends(get_db)):
    return get_attendance(db)

@router.get("/{Attendance_id}", response_model=Attendance)
def get_Attendance(Attendance_id: int, db: Session = Depends(get_db)):
    db_Attendance = get_attendance_by_id(db, Attendance_id)
    if not db_Attendance:
        raise HTTPException(status_code=404, detail="Attendance not found")
    return db_Attendance

@router.put("/{Attendance_id}", response_model=Attendance)
def update_Attendance_route(Attendance_id: int, Attendance_update: AttendanceUpdate, db: Session = Depends(get_db)):
    updated = update_attendance(db, Attendance_id, Attendance_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Attendance not found")
    return updated

@router.delete("/{Attendance_id}", response_model=Attendance)
def delete_Attendance_route(Attendance_id: int, db: Session = Depends(get_db)):
    deleted = delete_attendance(db, Attendance_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Attendance not found")
    return deleted