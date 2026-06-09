from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.models import Attendance
from app.schemas.schemas import AttendanceCreate, AttendanceUpdate
from app.core.security import get_current_user
from datetime import date

router = APIRouter(prefix="/attendance", tags=["Attendance"])

@router.get("/")
def get_attendance(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    records = db.query(Attendance).all()
    return {"attendance": records, "total": len(records)}

@router.post("/checkin", status_code=201)
def check_in(
    data: AttendanceCreate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    existing = db.query(Attendance).filter(
        Attendance.employee_id == data.employee_id,
        Attendance.date == data.date
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Already checked in today!")
    record = Attendance(
        employee_id=data.employee_id,
        date=data.date,
        check_in=data.check_in
    )
    db.add(record)
    db.commit()
    db.refresh(record)
    return {"message": "✅ Check in recorded!", "record": record}

@router.put("/checkout/{record_id}")
def check_out(
    record_id: int,
    data: AttendanceUpdate,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    record = db.query(Attendance).filter(Attendance.id == record_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Attendance record not found!")
    record.check_out = data.check_out
    record.working_hours = data.working_hours
    db.commit()
    db.refresh(record)
    return {"message": "✅ Check out recorded!", "record": record}

@router.get("/employee/{emp_id}")
def get_employee_attendance(
    emp_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    records = db.query(Attendance).filter(
        Attendance.employee_id == emp_id
    ).all()
    return {"attendance": records, "total": len(records)}