from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.deps import require_admin
from app import models

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/enrollments")
def view_all_enrollments(db: Session = Depends(get_db), admin=Depends(require_admin)):
    return db.query(models.Enrollment).all()


@router.get("/courses/{course_id}/enrollments")
def view_course_enrollments(course_id: int, db: Session = Depends(get_db), admin=Depends(require_admin)):
    course = db.query(models.Course).filter(models.Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    return db.query(models.Enrollment).filter(models.Enrollment.course_id == course_id).all()


@router.delete("/courses/{course_id}/remove/{user_id}")
def remove_student(course_id: int, user_id: int, db: Session = Depends(get_db), admin=Depends(require_admin)):
    enrollment = db.query(models.Enrollment).filter_by(course_id=course_id, user_id=user_id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")

    db.delete(enrollment)
    db.commit()
    return {"message": "Student removed successfully"}
