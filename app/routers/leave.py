from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import Leave
from app.schemas.schemas import LeaveCreate, LeaveResponse
from app.core.security import get_current_user

router = APIRouter(prefix="/leave", tags=["Leave Management"])

@router.get("/")
def get_leaves(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    leaves = db.query(Leave).all()
    return {"leaves": leaves, "total": len(leaves)}

@router.post("/", status_code=201)
def request_leave(
    leave: LeaveCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    new_leave = Leave(**leave.dict())
    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)
    return {"message": "✅ Leave request submitted!", "leave": new_leave}

@router.put("/{leave_id}/approve")
def approve_leave(
    leave_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    leave = db.query(Leave).filter(Leave.id == leave_id).first()
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found!")
    leave.status = "approved"
    db.commit()
    return {"message": "✅ Leave approved!"}

@router.put("/{leave_id}/reject")
def reject_leave(
    leave_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    leave = db.query(Leave).filter(Leave.id == leave_id).first()
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found!")
    leave.status = "rejected"
    db.commit()
    return {"message": "❌ Leave rejected!"}

@router.get("/employee/{emp_id}")
def get_employee_leaves(
    emp_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    leaves = db.query(Leave).filter(Leave.employee_id == emp_id).all()
    return {"leaves": leaves, "total": len(leaves)}