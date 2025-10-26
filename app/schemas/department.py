from pydantic import BaseModel

class DepartmentBase(BaseModel):
    name: str
    description: str = None

class DepartmentCreate(DepartmentBase):
    pass

class DepartmentUpdate(DepartmentBase):
    pass

class Department(DepartmentBase):
    id: int

    class Config:
        orm_mode = True
