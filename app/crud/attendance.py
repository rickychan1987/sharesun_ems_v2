from sqlalchemy.orm import Session
from app.models.attendance import Attendance
from app.schemas.attendance import AttendanceCreate, AttendanceUpdate

def create_attendance(db: Session, att: AttendanceCreate):
    db_att = Attendance(**att.dict())
    db.add(db_att)
    db.commit()
    db.refresh(db_att)
    return db_att

def get_attendance(db: Session, skip=0, limit=100):
    return db.query(Attendance).offset(skip).limit(limit).all()

def get_attendance_by_id(db: Session, Attendance_id: int):
    return db.query(Attendance).filter(Attendance.id == Attendance_id).first()

def update_attendance(db: Session, Attendance_id: int, Attendance_update: AttendanceUpdate):
    db_Attendance = db.query(Attendance).filter(Attendance.id == Attendance_id).first()
    if db_Attendance:
        for key, value in Attendance_update.dict(exclude_unset=True).items():
            setattr(db_Attendance, key, value)
        db.commit()
        db.refresh(db_Attendance)
    return db_Attendance

def delete_attendance(db: Session, Attendance_id: int):
    db_Attendance = db.query(Attendance).filter(Attendance.id == Attendance_id).first()
    if db_Attendance:
        db.delete(db_Attendance)
        db.commit()
    return db_Attendance