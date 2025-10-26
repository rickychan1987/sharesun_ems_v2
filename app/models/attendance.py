from sqlalchemy import Column, Integer, String, DateTime, func
from app.db.base import Base

class Attendance(Base):
    __tablename__ = "attendance"

    id = Column(Integer, primary_key=True, index=True)
    employeeid = Column(String(50), nullable=False)  # Just store as string
    checkin = Column(DateTime, nullable=False)
    checkout = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<Attendance(id={self.id}, employeeid='{self.employeeid}')>"
