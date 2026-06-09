from pydantic import BaseModel
from typing import Optional

# Auth
class UserRegister(BaseModel):
    username: str
    email: str
    password: str
    role: Optional[str] = "employee"

class TokenResponse(BaseModel):
    access_token: str
    token_type: str

# Department
class DepartmentCreate(BaseModel):
    name: str
    description: Optional[str] = None

class DepartmentResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    class Config:
        from_attributes = True

# Employee
class EmployeeCreate(BaseModel):
    employee_id: str
    full_name: str
    email: str
    phone: Optional[str] = None
    position: str
    salary: Optional[float] = 0.0
    hire_date: str
    department_id: int

class EmployeeUpdate(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    position: Optional[str] = None
    salary: Optional[float] = None
    hire_date: Optional[str] = None
    department_id: Optional[int] = None
    is_active: Optional[bool] = None

class EmployeeResponse(BaseModel):
    id: int
    employee_id: str
    full_name: str
    email: str
    phone: Optional[str]
    position: str
    salary: float
    hire_date: str
    is_active: bool
    department_id: Optional[int]
    class Config:
        from_attributes = True

# Attendance
class AttendanceCreate(BaseModel):
    employee_id: int
    date: str
    check_in: str

class AttendanceUpdate(BaseModel):
    check_out: str
    working_hours: Optional[float] = None

class AttendanceResponse(BaseModel):
    id: int
    date: str
    check_in: Optional[str]
    check_out: Optional[str]
    working_hours: Optional[float]
    employee_id: int
    class Config:
        from_attributes = True

# Leave
class LeaveCreate(BaseModel):
    employee_id: int
    leave_type: str
    start_date: str
    end_date: str
    reason: Optional[str] = None

class LeaveResponse(BaseModel):
    id: int
    leave_type: str
    start_date: str
    end_date: str
    reason: Optional[str]
    status: str
    employee_id: int
    class Config:
        from_attributes = True