from fastapi import FastAPI
from app.routers import classsubject_router 
from app.routers import class_router, student_router, teacher_router, subject_router
from sqlalchemy import text
from app.routers import invoice_router  # ← important
from app.routers import attendance_router  # ✅ add this import
from app.utils.database import Base, engine
from app.routers import timetable_router

Base.metadata.create_all(bind=engine)

from app.routers import (
    student_router,
    teacher_router,
    subject_router,
    class_router,
    classsubject_router,
    invoice_router,
)

app = FastAPI()

app.include_router(class_router)
app.include_router(student_router)
app.include_router(teacher_router)
app.include_router(subject_router)
app.include_router(invoice_router.router)
app.include_router(attendance_router.router)  # ✅ include the router
app.include_router(timetable_router.router)




@app.get("/")
def root():
    return {"message": "Welcome to School Management API"}


# ✅ Root endpoint
@app.get("/")
def root():
    return {"message": "School backend API running successfully and connected to MySQL!"}

# ✅ Test database connection endpoint
@app.get("/test-db")
def test_db():
    """Simple route to verify MySQL database connection."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return {"status": "✅ Database connection successful!"}
    except Exception as e:
        return {"status": "❌ Database connection failed", "error": str(e)}
