from fastapi import HTTPException
from sqlalchemy.orm import Session
from app import models


def enroll_student(db: Session, user_id: int, course_id: int):
    course = db.query(models.Course).filter(models.Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    if not course.is_active:
        raise HTTPException(status_code=400, detail="Course is inactive")

    existing = db.query(models.Enrollment).filter_by(user_id=user_id, course_id=course_id).first()
    if existing:
        raise HTTPException(status_code=400, detail="Already enrolled in this course")

    enrolled_count = db.query(models.Enrollment).filter_by(course_id=course_id).count()
    if enrolled_count >= course.capacity:
        raise HTTPException(status_code=400, detail="Course is full")

    enrollment = models.Enrollment(user_id=user_id, course_id=course_id)
    db.add(enrollment)
    db.commit()
    db.refresh(enrollment)
    return enrollment


def deregister_student(db: Session, user_id: int, course_id: int):
    enrollment = db.query(models.Enrollment).filter_by(user_id=user_id, course_id=course_id).first()
    if not enrollment:
        raise HTTPException(status_code=404, detail="Enrollment not found")

    db.delete(enrollment)
    db.commit()
    return {"message": "Deregistered successfully"}
