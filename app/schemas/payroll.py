from pydantic import BaseModel
from datetime import date

class PayrollBase(BaseModel):
    employee_id: int
    base_salary: float
    bonus: float = 0.0
    deductions: float = 0.0
    net_pay: float
    pay_date: date

class PayrollCreate(PayrollBase):
    pass

class PayrollUpdate(PayrollBase):
    pass

class Payroll(PayrollBase):
    id: int

    class Config:
        orm_mode = True
