from pydantic import BaseModel
from datetime import date

class LeaveBase(BaseModel):
    employee_id: int
    start_date: date
    end_date: date
    reason: str = None
    status: str = "pending"

class LeaveCreate(LeaveBase):
    pass

class LeaveUpdate(LeaveBase):
    pass

class Leave(LeaveBase):
    id: int

    class Config:
        orm_mode = True
