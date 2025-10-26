from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import SessionLocal
from app.schemas.payroll import PayrollCreate, Payroll, PayrollUpdate
from app.crud.payroll import (
    create_Payroll, 
    get_Payrolls,
    get_Payroll_by_id,
    update_Payroll,
    delete_Payroll
)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=Payroll)
def add_Payroll(payroll: PayrollCreate, db: Session = Depends(get_db)):
    return create_Payroll(db, payroll)

@router.get("/", response_model=list[Payroll])
def list_Payrolls(db: Session = Depends(get_db)):
    return get_Payrolls(db)

@router.get("/{Payroll_id}", response_model=Payroll)
def get_Payroll(Payroll_id: int, db: Session = Depends(get_db)):
    db_Payroll = get_Payroll_by_id(db, Payroll_id)
    if not db_Payroll:
        raise HTTPException(status_code=404, detail="Payroll not found")
    return db_Payroll

@router.put("/{Payroll_id}", response_model=Payroll)
def update_Payroll_route(Payroll_id: int, Payroll_update: PayrollUpdate, db: Session = Depends(get_db)):
    updated = update_Payroll(db, Payroll_id, Payroll_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Payroll not found")
    return updated

@router.delete("/{Payroll_id}", response_model=Payroll)
def delete_Payroll_route(Payroll_id: int, db: Session = Depends(get_db)):
    deleted = delete_Payroll(db, Payroll_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Payroll not found")
    return deleted