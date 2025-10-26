from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.employee import EmployeeCreate, Employee, EmployeeUpdate
from app.crud.employee import (
    create_employee, 
    get_employees, 
    get_employee_by_id, 
    update_employee, 
    delete_employee
)
from app.api.dependencies import get_current_active_user, require_role
from app.schemas.user import User


router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Employee)
def add_employee(
    emp: EmployeeCreate, 
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_active_user)  # Add this
):
    return create_employee(db, emp)

@router.get("/", response_model=list[Employee])
def list_employees(db: Session = Depends(get_db)):
    return get_employees(db)

@router.get("/{employee_id}", response_model=Employee)
def get_Employee(Employee_id: int, db: Session = Depends(get_db)):
    db_Employee = get_employee_by_id(db, Employee_id)
    if not db_Employee:
        raise HTTPException(status_code=404, detail="Employee not found")
    return db_Employee

@router.put("/{employee_id}", response_model=Employee)
def update_Employee_route(Employee_id: int, Employee_update: EmployeeUpdate, db: Session = Depends(get_db)):
    updated = update_employee(db, Employee_id, Employee_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return updated

@router.delete("/{employee_id}", response_model=Employee)
def delete_employee_route(
    employee_id: int, 
    db: Session = Depends(get_db),
    current_user: User = Depends(require_role("admin"))  # Only admins
):
    deleted = delete_employee(db, employee_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    return deleted