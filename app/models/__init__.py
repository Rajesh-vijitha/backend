# app/models/__init__.py

from app.utils.database import Base

# ✅ Import all model files so SQLAlchemy knows them before relationships are set up
from app.models.parent import Parent
# app/models/__init__.py

from app.models.student_model import Student
from .class_model import Class
from app.models.attendance import Attendance
from app.models.invoice import Invoice
from app.models.timetable import Timetable
from app.models.exam import Exam
from app.models.student_management import StudentModel as StudentManagement


__all__ = [
    "Student",
    "Parent",
    "Invoice",
    "Timetable",
    "Exam",
    "StudentManagement",
    "Base"
]
