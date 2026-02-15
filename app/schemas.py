from pydantic import BaseModel, EmailStr, Field
from datetime import datetime


# ---------- AUTH / USERS ----------
class UserRegister(BaseModel):
    name: str = Field(min_length=2)
    email: EmailStr
    password: str = Field(min_length=6)
    role: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    is_active: bool

    class Config:
        from_attributes = True


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- COURSES ----------
class CourseCreate(BaseModel):
    title: str = Field(min_length=2)
    code: str = Field(min_length=2)
    capacity: int = Field(gt=0)


class CourseUpdate(BaseModel):
    title: str | None = None
    code: str | None = None
    capacity: int | None = Field(default=None, gt=0)
    is_active: bool | None = None


class CourseOut(BaseModel):
    id: int
    title: str
    code: str
    capacity: int
    is_active: bool

    class Config:
        from_attributes = True


# ---------- ENROLLMENTS ----------
class EnrollmentOut(BaseModel):
    id: int
    user_id: int
    course_id: int
    created_at: datetime

    class Config:
        from_attributes = True
