from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.schemas import CourseCreate, CourseOut, CourseUpdate
from app.deps import require_admin
from app.services.course_service import create_course, update_course
from app import models

router = APIRouter(prefix="/courses", tags=["Courses"])


@router.get("/", response_model=list[CourseOut])
def list_active_courses(db: Session = Depends(get_db)):
    return db.query(models.Course).filter(models.Course.is_active == True).all()


@router.get("/{course_id}", response_model=CourseOut)
def get_course(course_id: int, db: Session = Depends(get_db)):
    course = db.query(models.Course).filter(models.Course.id == course_id).first()
    if not course:
        raise HTTPException(status_code=404, detail="Course not found")
    return course


@router.post("/", response_model=CourseOut)
def admin_create_course(payload: CourseCreate, db: Session = Depends(get_db), admin=Depends(require_admin)):
    return create_course(db, payload.title, payload.code, payload.capacity)


@router.put("/{course_id}", response_model=CourseOut)
def admin_update_course(course_id: int, payload: CourseUpdate, db: Session = Depends(get_db), admin=Depends(require_admin)):
    return update_course(
        db=db,
        course_id=course_id,
        title=payload.title,
        code=payload.code,
        capacity=payload.capacity,
        is_active=payload.is_active
    )
