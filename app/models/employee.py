from sqlalchemy import Column, Integer, String, Date, DateTime, func
from app.db.base import Base

class Employee(Base):
    __tablename__ = "employees"

    # Primary Key
    id = Column(Integer, primary_key=True, index=True)
    
    # Basic Information
    employeeid = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(255), index=True, nullable=True)
    email = Column(String(255), unique=True, nullable=True)
    phone = Column(String(20), nullable=True)
    
    # Department & Position (Store as regular fields, not foreign keys)
    department = Column(String(255), nullable=True)
    positionid = Column(Integer, nullable=True)  # Just store the ID
    
    # Address Information
    address = Column(String(500), nullable=True)
    city = Column(String(100), nullable=True)
    state = Column(String(100), nullable=True)
    postalcode = Column(String(20), nullable=True)
    country = Column(String(100), nullable=True)
    
    # Identification
    idcardtype = Column(String(50), nullable=True)
    idcardnumber = Column(String(100), nullable=True)
    dateofbirth = Column(Date, nullable=True)
    
    # PHOTO FIELD
    photo = Column(String(500), nullable=True)
    
    # Metadata
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())

    def __repr__(self):
        return f"<Employee(id={self.id}, employeeid='{self.employeeid}', name='{self.name}')>"
