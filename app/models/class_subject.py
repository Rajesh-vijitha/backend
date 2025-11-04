from sqlalchemy import Column, Integer, String
from app.database import Base

class ClassSubject(Base):
    __tablename__ = "classsubject"

    id = Column(Integer, primary_key=True, index=True)
    ClassName = Column(String(100), nullable=False)
    SubjectName = Column(String(100), nullable=False)

    def __repr__(self):
        return f"<ClassSubject(id={self.id}, ClassName='{self.ClassName}', SubjectName='{self.SubjectName}')>"
