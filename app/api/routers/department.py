from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.department import DepartmentCreate, Department, DepartmentUpdate
from app.crud.department import (
    create_department, 
    get_departments,
    update_department,
    delete_department,
    get_department_by_id
)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Department)
def add_department(department: DepartmentCreate, db: Session = Depends(get_db)):
    return create_department(db, department)

@router.get("/", response_model=list[Department])
def list_departments(db: Session = Depends(get_db)):
    return get_departments(db)

@router.get("/{department_id}", response_model=Department)
def get_Department(Department_id: int, db: Session = Depends(get_db)):
    db_Department = get_department_by_id(db, Department_id)
    if not db_Department:
        raise HTTPException(status_code=404, detail="Department not found")
    return db_Department

@router.put("/{department_id}", response_model=Department)
def update_Department_route(Department_id: int, Department_update: DepartmentUpdate, db: Session = Depends(get_db)):
    updated = update_department(db, Department_id, Department_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Department not found")
    return updated

@router.delete("/{department_id}", response_model=Department)
def delete_Department_route(Department_id: int, db: Session = Depends(get_db)):
    deleted = delete_department(db, Department_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Department not found")
    return deleted