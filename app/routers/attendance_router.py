# app/routers/attendance_router.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas

router = APIRouter(
    prefix="/attendance",
    tags=["Attendance"]
)

@router.get("/")
def get_all_attendance(db: Session = Depends(get_db)):
    attendance_records = db.query(models.Attendance).all()
    if not attendance_records:
        raise HTTPException(status_code=404, detail="No attendance records found")
    return attendance_records
