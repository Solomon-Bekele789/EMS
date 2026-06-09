from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from app.database import get_db
from app.models.models import Employee
from app.schemas.schemas import EmployeeCreate, EmployeeUpdate, EmployeeResponse
from app.core.security import get_current_user

router = APIRouter(prefix="/employees", tags=["Employees"])

@router.get("/")
def get_employees(
    search: Optional[str] = None,
    department_id: Optional[int] = None,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    query = db.query(Employee)
    if search:
        query = query.filter(Employee.full_name.contains(search))
    if department_id:
        query = query.filter(Employee.department_id == department_id)
    employees = query.all()
    return {"employees": employees, "total": len(employees)}

@router.post("/", status_code=201)
def create_employee(
    emp: EmployeeCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    existing = db.query(Employee).filter(Employee.email == emp.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Employee email already exists!")
    new_emp = Employee(**emp.dict())
    db.add(new_emp)
    db.commit()
    db.refresh(new_emp)
    return {"message": f"✅ Employee '{emp.full_name}' added!", "employee": new_emp}

@router.get("/{emp_id}")
def get_employee(
    emp_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found!")
    return emp

@router.put("/{emp_id}")
def update_employee(
    emp_id: int,
    updated: EmployeeUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found!")
    for field, value in updated.dict(exclude_none=True).items():
        setattr(emp, field, value)
    db.commit()
    db.refresh(emp)
    return {"message": "✅ Employee updated!", "employee": emp}

@router.delete("/{emp_id}")
def delete_employee(
    emp_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    emp = db.query(Employee).filter(Employee.id == emp_id).first()
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found!")
    db.delete(emp)
    db.commit()
    return {"message": f"🗑️ Employee deleted!"}