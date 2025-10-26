from sqlalchemy.orm import Session
from app.models.employee import Employee
from app.schemas.employee import EmployeeCreate, EmployeeUpdate

def create_employee(db: Session, employee: EmployeeCreate):
    db_employee = Employee(**employee.dict())
    db.add(db_employee)
    db.commit()
    db.refresh(db_employee)
    return db_employee

def get_employees(db: Session, skip=0, limit=100):
    return db.query(Employee).offset(skip).limit(limit).all()

def get_employee_by_id(db: Session, Employee_id: int):
    return db.query(Employee).filter(Employee.id == Employee_id).first()

def update_employee(db: Session, Employee_id: int, Employee_update: EmployeeUpdate):
    db_Employee = db.query(Employee).filter(Employee.id == Employee_id).first()
    if db_Employee:
        for key, value in Employee_update.dict(exclude_unset=True).items():
            setattr(db_Employee, key, value)
        db.commit()
        db.refresh(db_Employee)
    return db_Employee

def delete_employee(db: Session, Employee_id: int):
    db_Employee = db.query(Employee).filter(Employee.id == Employee_id).first()
    if db_Employee:
        db.delete(db_Employee)
        db.commit()
    return db_Employee