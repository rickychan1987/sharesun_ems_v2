from sqlalchemy import Column, Integer, String, Date, DateTime, func
from app.db.base import Base

class Leave(Base):
    __tablename__ = "leaves"

    id = Column(Integer, primary_key=True, index=True)
    employeeid = Column(String(50), nullable=False)  # Just store as string
    startdate = Column(Date, nullable=False)
    enddate = Column(Date, nullable=False)
    reason = Column(String(500), nullable=True)
    status = Column(String(50), default="pending")  # pending, approved, rejected
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<Leave(id={self.id}, employeeid='{self.employeeid}')>"
