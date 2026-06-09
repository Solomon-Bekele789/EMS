from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from datetime import date
from app.database import get_db
from app.models.models import Employee, Department, Attendance, Leave
from app.core.security import get_current_user

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/stats")
def get_stats(
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    today = str(date.today())
    total_employees = db.query(Employee).filter(Employee.is_active == True).count()
    total_departments = db.query(Department).count()
    present_today = db.query(Attendance).filter(
        Attendance.date == today
    ).count()
    absent_today = total_employees - present_today
    pending_leaves = db.query(Leave).filter(
        Leave.status == "pending"
    ).count()
    return {
        "total_employees": total_employees,
        "total_departments": total_departments,
        "present_today": present_today,
        "absent_today": absent_today,
        "pending_leaves": pending_leaves,
        "date": today
    }