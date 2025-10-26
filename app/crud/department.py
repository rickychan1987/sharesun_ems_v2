from sqlalchemy.orm import Session
from app.models.department import Department
from app.schemas.department import DepartmentCreate, DepartmentUpdate

def create_department(db: Session, department: DepartmentCreate):
    db_department = Department(**department.dict())
    db.add(db_department)
    db.commit()
    db.refresh(db_department)
    return db_department

def get_departments(db: Session, skip=0, limit=100):
    return db.query(Department).offset(skip).limit(limit).all()

def get_department_by_id(db: Session, Department_id: int):
    return db.query(Department).filter(Department.id == Department_id).first()

def update_department(db: Session, Department_id: int, Department_update: DepartmentUpdate):
    db_Department = db.query(Department).filter(Department.id == Department_id).first()
    if db_Department:
        for key, value in Department_update.dict(exclude_unset=True).items():
            setattr(db_Department, key, value)
        db.commit()
        db.refresh(db_Department)
    return db_Department

def delete_department(db: Session, Department_id: int):
    db_Department = db.query(Department).filter(Department.id == Department_id).first()
    if db_Department:
        db.delete(db_Department)
        db.commit()
    return db_Department