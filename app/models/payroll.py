from sqlalchemy import Column, Integer, String, Float, Date, DateTime, func
from app.db.base import Base

class Payroll(Base):
    __tablename__ = "payroll"

    id = Column(Integer, primary_key=True, index=True)
    employeeid = Column(String(50), nullable=False)  # Just store as string
    basesalary = Column(Float, nullable=False)
    bonus = Column(Float, default=0)
    deductions = Column(Float, default=0)
    netpay = Column(Float, nullable=False)
    paydate = Column(Date, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<Payroll(id={self.id}, employeeid='{self.employeeid}')>"
