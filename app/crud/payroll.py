from sqlalchemy.orm import Session
from app.models.payroll import Payroll
from app.schemas.payroll import PayrollCreate, PayrollUpdate

def create_Payroll(db: Session, payroll: PayrollCreate):
    db_payroll = Payroll(**payroll.dict())
    db.add(db_payroll)
    db.commit()
    db.refresh(db_payroll)
    return db_payroll

def get_Payrolls(db: Session, skip=0, limit=100):
    return db.query(Payroll).offset(skip).limit(limit).all()

def get_Payroll_by_id(db: Session, payroll_id: int):
    return db.query(Payroll).filter(Payroll.id == payroll_id).first()

def update_Payroll(db: Session, payroll_id: int, Payroll_update: PayrollUpdate):
    db_Payroll = db.query(Payroll).filter(Payroll.id == payroll_id).first()
    if db_Payroll:
        for key, value in Payroll_update.dict(exclude_unset=True).items():
            setattr(db_Payroll, key, value)
        db.commit()
        db.refresh(db_Payroll)
    return db_Payroll

def delete_Payroll(db: Session, payroll_id: int):
    db_Payroll = db.query(Payroll).filter(Payroll.id == payroll_id).first()
    if db_Payroll:
        db.delete(db_Payroll)
        db.commit()
    return db_Payroll