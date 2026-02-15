from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.deps import require_student
from app.schemas import EnrollmentOut
from app.services.enrollment_service import enroll_student, deregister_student

router = APIRouter(prefix="/enrollments", tags=["Enrollments"])


@router.post("/{course_id}", response_model=EnrollmentOut)
def enroll(course_id: int, db: Session = Depends(get_db), student=Depends(require_student)):
    return enroll_student(db, student.id, course_id)


@router.delete("/{course_id}")
def deregister(course_id: int, db: Session = Depends(get_db), student=Depends(require_student)):
    return deregister_student(db, student.id, course_id)
