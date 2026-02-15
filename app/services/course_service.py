from fastapi import HTTPException
from sqlalchemy.orm import Session
from app import models


def create_course(db: Session, title: str, code: str, capacity: int):
    if capacity <= 0:
        raise HTTPException(status_code=400, detail="Capacity must be greater than zero")

    existing = db.query(models.Course).filter(models.Course.code == code).first()
    if existing:
        raise HTTPException(status_code=400, detail="Course code already exists")

    course = models.Course(title=title, code=code, capacity=capacity, is_active=True)

    db.add(course)
    db.commit()
    db.refresh(course)
    return course


def update_course(db: Session, course_id: int, title=None, code=None, capacity=None, is_active=None):
    course = db.query(models.Course).filter(models.Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")

    if code and code != course.code:
        existing = db.query(models.Course).filter(models.Course.code == code).first()
        if existing:
            raise HTTPException(status_code=400, detail="Course code already exists")

    if capacity is not None and capacity <= 0:
        raise HTTPException(status_code=400, detail="Capacity must be greater than zero")

    if title is not None:
        course.title = title
    if code is not None:
        course.code = code
    if capacity is not None:
        course.capacity = capacity
    if is_active is not None:
        course.is_active = is_active

    db.commit()
    db.refresh(course)
    return course
